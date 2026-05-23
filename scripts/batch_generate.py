#!/usr/bin/env python3
"""
AI漫剧批量生成调度脚本 v3.0
批量生成分镜素材、并行处理、进度跟踪、断点续传（统一Schema v1.0）
"""

import argparse
import json
import sys
import time
import os
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

SCHEMA_VERSION = "1.0"

def load_json(file_path):
    """加载JSON文件"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(data, file_path):
    """保存JSON文件"""
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_checkpoint(checkpoint_file):
    """加载断点续传检查点"""
    if os.path.exists(checkpoint_file):
        return load_json(checkpoint_file)
    return None

def save_checkpoint(checkpoint_file, completed_shots, failed_shots):
    """保存断点续传检查点"""
    checkpoint = {
        "completed_shots": completed_shots,
        "failed_shots": failed_shots,
        "updated_at": datetime.now().isoformat()
    }
    save_json(checkpoint, checkpoint_file)
    print(f"[断点] 已保存检查点到 {checkpoint_file}")

def generate_single_shot(prompt_data, shot_id, api_config=None):
    """生成单个镜头"""
    prompt = prompt_data.get("prompt", "")
    duration = prompt_data.get("duration", 6)
    
    # 模拟生成过程（实际使用时调用即梦AI API）
    time.sleep(0.3)
    
    return {
        "shot_id": shot_id,
        "status": "success",
        "video_path": f"generated/{shot_id}.mp4",
        "thumbnail_path": f"generated/{shot_id}_thumb.jpg",
        "prompt": prompt,
        "duration": duration,
        "generated_at": datetime.now().isoformat(),
        "retry_count": 0
    }

def batch_generate(prompts_file, parallel=3, retry=2, resume=False, checkpoint_file="batch_checkpoint.json"):
    """批量生成视频"""
    data = load_json(prompts_file)
    episodes = data.get("episodes", [])
    
    # 收集所有镜头
    all_shots = []
    for episode in episodes:
        episode_num = episode.get("episode", 1)
        prompts = episode.get("prompts", [])
        for prompt_item in prompts:
            shot_id = prompt_item.get("shot_id", "")
            all_shots.append({
                "episode": episode_num,
                "shot_id": shot_id,
                "prompt_data": prompt_item
            })
    
    total_shots = len(all_shots)
    print(f"\n{'='*60}")
    print(f"批量生成任务开始")
    print(f"总镜头数: {total_shots}, 并行数: {parallel}, 重试次数: {retry}")
    print(f"断点续传: {'启用' if resume else '禁用'}")
    print(f"{'='*60}\n")
    
    # 断点续传处理
    completed_shots = []
    failed_shots = []
    results = []
    
    if resume and os.path.exists(checkpoint_file):
        checkpoint = load_checkpoint(checkpoint_file)
        if checkpoint:
            completed_shots = checkpoint.get("completed_shots", [])
            failed_shots = checkpoint.get("failed_shots", [])
            completed_ids = {s["shot_id"] for s in completed_shots}
            print(f"[断点] 加载检查点: 已完成 {len(completed_shots)} 个, 失败 {len(failed_shots)} 个")
            # 过滤掉已完成的任务
            all_shots = [s for s in all_shots if s["shot_id"] not in completed_ids]
    
    # 进度跟踪
    start_time = time.time()
    success_count = len(completed_shots)
    fail_count = len(failed_shots)
    
    def progress_bar(current, total, prefix='', length=40):
        """显示进度条"""
        percent = current / total * 100
        filled = int(length * current / total)
        bar = '█' * filled + '░' * (length - filled)
        elapsed = time.time() - start_time
        speed = current / elapsed if elapsed > 0 else 0
        remaining = (total - current) / speed if speed > 0 else 0
        return f"\r{prefix} |{bar}| {current}/{total} ({percent:.1f}%) 速度:{speed:.1f}/s 剩余:{remaining:.0f}s"
    
    print(f"开始生成剩余 {len(all_shots)} 个镜头...")
    
    # 并行生成
    with ThreadPoolExecutor(max_workers=parallel) as executor:
        futures = {}
        
        for shot in all_shots:
            future = executor.submit(
                generate_single_shot,
                shot["prompt_data"],
                shot["shot_id"]
            )
            futures[future] = shot
        
        # 收集结果
        for future in as_completed(futures):
            shot = futures[future]
            try:
                result = future.result()
                results.append(result)
                completed_shots.append({
                    "shot_id": shot["shot_id"],
                    "episode": shot["episode"],
                    "completed_at": result["generated_at"],
                    "video_path": result["video_path"]
                })
                success_count += 1
                
                # 更新检查点
                save_checkpoint(checkpoint_file, completed_shots, failed_shots)
                
                # 显示进度
                sys.stdout.write(progress_bar(success_count + fail_count, total_shots, '生成进度'))
                sys.stdout.flush()
                
            except Exception as e:
                failed_shots.append({
                    "shot_id": shot["shot_id"],
                    "episode": shot["episode"],
                    "error": str(e),
                    "retry_count": 0,
                    "last_retry_at": datetime.now().isoformat()
                })
                fail_count += 1
                sys.stdout.write(progress_bar(success_count + fail_count, total_shots, '生成进度'))
                sys.stdout.flush()
    
    # 重试失败任务
    for attempt in range(retry):
        if not failed_shots:
            break
        
        print(f"\n\n{'='*60}")
        print(f"开始第 {attempt + 1} 次重试，失败任务数: {len(failed_shots)}")
        print(f"{'='*60}")
        
        new_failed = []
        for shot_info in failed_shots:
            try:
                # 重新获取prompt_data
                prompt_data = None
                for ep in episodes:
                    for p in ep.get("prompts", []):
                        if p.get("shot_id") == shot_info["shot_id"]:
                            prompt_data = p
                            break
                
                if prompt_data:
                    result = generate_single_shot(prompt_data, shot_info["shot_id"])
                    results.append(result)
                    completed_shots.append({
                        "shot_id": shot_info["shot_id"],
                        "episode": shot_info["episode"],
                        "completed_at": result["generated_at"],
                        "video_path": result["video_path"]
                    })
                    success_count += 1
                    fail_count -= 1
                    
                    # 更新检查点
                    save_checkpoint(checkpoint_file, completed_shots, failed_shots)
                    
                    print(f"[重试成功] {shot_info['shot_id']}")
            except Exception as e:
                shot_info["retry_count"] = attempt + 1
                shot_info["last_retry_at"] = datetime.now().isoformat()
                new_failed.append(shot_info)
                print(f"[重试失败] {shot_info['shot_id']}: {str(e)}")
        
        failed_shots = new_failed
    
    # 完成
    end_time = time.time()
    duration = end_time - start_time
    
    print(f"\n\n{'='*60}")
    print(f"批量生成完成!")
    print(f"{'='*60}")
    
    # 生成报告
    report = {
        "schema_version": SCHEMA_VERSION,
        "status": "completed",
        "meta": {
            "generator": "AI Comic Drama Producer",
            "version": "3.0",
            "created_at": datetime.now().isoformat(),
            "schema_version": SCHEMA_VERSION,
            "source_prompts": prompts_file,
            "checkpoint_file": checkpoint_file
        },
        "summary": {
            "total_shots": total_shots,
            "success_count": success_count,
            "failed_count": len(failed_shots),
            "skipped_count": total_shots - len(all_shots),
            "success_rate": f"{success_count / total_shots * 100:.1f}%",
            "total_duration_seconds": f"{duration:.1f}s",
            "average_per_shot": f"{duration / total_shots:.1f}s",
            "parallel": parallel,
            "retry": retry
        },
        "progress": {
            "current": success_count + len(failed_shots),
            "total": total_shots,
            "percentage": (success_count + len(failed_shots)) / total_shots * 100,
            "current_episode": max([s["episode"] for s in completed_shots]) if completed_shots else 1,
            "current_shot": len(completed_shots)
        },
        "results": results,
        "failed_shots": failed_shots,
        "completed_at": datetime.now().isoformat()
    }
    
    # 删除检查点文件（任务完成）
    if os.path.exists(checkpoint_file) and len(failed_shots) == 0:
        os.remove(checkpoint_file)
        print(f"[清理] 已删除检查点文件")
    
    return report

def main():
    parser = argparse.ArgumentParser(description="AI漫剧批量生成调度脚本 v3.0")
    parser.add_argument("--prompts", type=str, required=True, help="提示词JSON文件路径")
    parser.add_argument("--parallel", type=int, default=3, help="并行生成数量")
    parser.add_argument("--retry", type=int, default=2, help="失败重试次数")
    parser.add_argument("--resume", action="store_true", help="启用断点续传")
    parser.add_argument("--checkpoint", type=str, default="batch_checkpoint.json", help="检查点文件路径")
    parser.add_argument("--output", type=str, default="batch_report.json", help="输出报告文件路径")
    
    args = parser.parse_args()
    
    # 执行批量生成
    report = batch_generate(
        args.prompts, 
        args.parallel, 
        args.retry, 
        args.resume,
        args.checkpoint
    )
    
    # 写入报告
    save_json(report, args.output)
    
    # 输出JSON到stdout
    print(json.dumps(report, ensure_ascii=False, indent=2))
    
    return 0 if report["summary"]["failed_count"] == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
