#!/usr/bin/env python3
"""
ms-swift 基础微调示例
这个脚本展示如何使用 ms-swift 进行基础的模型微调
"""

import os
import subprocess
import sys
from pathlib import Path

def run_basic_finetune():
    """运行基础微调任务"""
    
    # 配置参数
    config = {
        "model": "Qwen/Qwen2.5-7B-Instruct",
        "train_type": "lora",
        "dataset": "AI-ModelScope/alpaca-gpt4-data-zh#1000",
        "torch_dtype": "bfloat16",
        "num_train_epochs": 3,
        "per_device_train_batch_size": 2,
        "learning_rate": 1e-4,
        "lora_rank": 8,
        "lora_alpha": 32,
        "target_modules": "all-linear",
        "gradient_accumulation_steps": 8,
        "max_length": 2048,
        "output_dir": "./output",
        "logging_steps": 10,
        "save_steps": 100,
        "eval_steps": 100,
        "warmup_ratio": 0.03,
        "weight_decay": 0.01,
        "max_grad_norm": 1.0
    }
    
    # 构建命令
    cmd = ["swift", "sft"]
    for key, value in config.items():
        cmd.extend([f"--{key}", str(value)])
    
    # 设置环境变量
    env = os.environ.copy()
    env["CUDA_VISIBLE_DEVICES"] = "0"  # 使用第一张 GPU
    
    print("开始微调...")
    print(f"命令: {' '.join(cmd)}")
    
    try:
        # 运行微调
        result = subprocess.run(cmd, env=env, check=True, capture_output=True, text=True)
        print("微调完成！")
        print(result.stdout)
        
        # 返回输出目录
        return config["output_dir"]
        
    except subprocess.CalledProcessError as e:
        print(f"微调失败: {e}")
        print(f"错误输出: {e.stderr}")
        sys.exit(1)

def run_inference(checkpoint_path):
    """运行推理测试"""
    
    # 找到最新的检查点
    checkpoint_dir = Path(checkpoint_path)
    checkpoints = list(checkpoint_dir.glob("*/checkpoint-*"))
    
    if not checkpoints:
        print("未找到检查点文件")
        return
    
    # 选择最新的检查点
    latest_checkpoint = max(checkpoints, key=lambda x: int(x.name.split('-')[1]))
    
    print(f"使用检查点: {latest_checkpoint}")
    
    # 构建推理命令
    cmd = [
        "swift", "infer",
        "--adapters", str(latest_checkpoint),
        "--stream", "true",
        "--temperature", "0.7",
        "--max_new_tokens", "2048"
    ]
    
    # 设置环境变量
    env = os.environ.copy()
    env["CUDA_VISIBLE_DEVICES"] = "0"
    
    print("启动推理...")
    print(f"命令: {' '.join(cmd)}")
    
    try:
        # 运行推理（交互模式）
        subprocess.run(cmd, env=env, check=True)
    except subprocess.CalledProcessError as e:
        print(f"推理失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    print("=== ms-swift 基础微调示例 ===")
    
    # 检查是否安装了 ms-swift
    try:
        subprocess.run(["swift", "--version"], check=True, capture_output=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("错误: 未找到 swift 命令，请先安装 ms-swift")
        print("安装命令: pip install ms-swift[all]")
        sys.exit(1)
    
    # 运行微调
    output_dir = run_basic_finetune()
    
    # 询问是否运行推理
    while True:
        choice = input("\n是否运行推理测试？(y/n): ").strip().lower()
        if choice in ['y', 'yes']:
            run_inference(output_dir)
            break
        elif choice in ['n', 'no']:
            print("微调完成，检查点保存在:", output_dir)
            break
        else:
            print("请输入 y 或 n")