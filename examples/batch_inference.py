#!/usr/bin/env python3
"""
ms-swift 批量推理示例
这个脚本展示如何使用微调后的模型进行批量推理
"""

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import List, Dict, Any

def create_test_data():
    """创建测试数据"""
    test_data = [
        {
            "instruction": "请介绍一下人工智能的发展历史",
            "input": "",
            "output": ""
        },
        {
            "instruction": "解释什么是机器学习",
            "input": "",
            "output": ""
        },
        {
            "instruction": "写一个Python函数计算斐波那契数列",
            "input": "请写一个函数，输入n，返回第n个斐波那契数",
            "output": ""
        },
        {
            "instruction": "翻译以下英文句子",
            "input": "The quick brown fox jumps over the lazy dog.",
            "output": ""
        },
        {
            "instruction": "总结以下文本的主要内容",
            "input": "人工智能（AI）是计算机科学的一个分支，它试图理解智能的实质，并生产出一种新的能以人类智能相似的方式做出反应的智能机器。",
            "output": ""
        }
    ]
    
    # 保存测试数据
    test_file = "test_data.json"
    with open(test_file, 'w', encoding='utf-8') as f:
        json.dump(test_data, f, ensure_ascii=False, indent=2)
    
    print(f"测试数据已保存到: {test_file}")
    return test_file

def run_batch_inference(checkpoint_path: str, test_file: str, output_file: str = "results.json"):
    """运行批量推理"""
    
    print(f"开始批量推理...")
    print(f"检查点: {checkpoint_path}")
    print(f"测试数据: {test_file}")
    print(f"输出文件: {output_file}")
    
    # 构建推理命令
    cmd = [
        "swift", "infer",
        "--adapters", checkpoint_path,
        "--eval_dataset", test_file,
        "--output_path", output_file,
        "--temperature", "0.7",
        "--max_new_tokens", "1024",
        "--batch_size", "1"  # 批量大小
    ]
    
    # 设置环境变量
    env = os.environ.copy()
    env["CUDA_VISIBLE_DEVICES"] = "0"
    
    try:
        result = subprocess.run(cmd, env=env, check=True, capture_output=True, text=True)
        print("批量推理完成！")
        print(result.stdout)
        return output_file
        
    except subprocess.CalledProcessError as e:
        print(f"批量推理失败: {e}")
        print(f"错误输出: {e.stderr}")
        return None

def analyze_results(results_file: str):
    """分析推理结果"""
    
    if not os.path.exists(results_file):
        print(f"结果文件不存在: {results_file}")
        return
    
    try:
        with open(results_file, 'r', encoding='utf-8') as f:
            results = json.load(f)
        
        print(f"\n=== 推理结果分析 ===")
        print(f"总共处理: {len(results)} 个样本")
        
        for i, result in enumerate(results):
            print(f"\n--- 样本 {i+1} ---")
            print(f"指令: {result.get('instruction', 'N/A')}")
            if result.get('input'):
                print(f"输入: {result['input']}")
            print(f"输出: {result.get('response', result.get('output', 'N/A'))}")
            print("-" * 50)
            
    except Exception as e:
        print(f"分析结果时出错: {e}")

def interactive_inference(checkpoint_path: str):
    """交互式推理"""
    
    print("\n=== 交互式推理模式 ===")
    print("输入 'quit' 或 'exit' 退出")
    
    # 构建推理命令
    cmd = [
        "swift", "infer",
        "--adapters", checkpoint_path,
        "--stream", "true",
        "--temperature", "0.7",
        "--max_new_tokens", "1024"
    ]
    
    # 设置环境变量
    env = os.environ.copy()
    env["CUDA_VISIBLE_DEVICES"] = "0"
    
    try:
        subprocess.run(cmd, env=env, check=True)
    except subprocess.CalledProcessError as e:
        print(f"交互式推理失败: {e}")

def find_latest_checkpoint(output_dir: str) -> str:
    """找到最新的检查点"""
    
    output_path = Path(output_dir)
    if not output_path.exists():
        raise FileNotFoundError(f"输出目录不存在: {output_dir}")
    
    # 查找所有检查点目录
    checkpoints = []
    for subdir in output_path.iterdir():
        if subdir.is_dir():
            checkpoint_dirs = list(subdir.glob("checkpoint-*"))
            checkpoints.extend(checkpoint_dirs)
    
    if not checkpoints:
        raise FileNotFoundError(f"在 {output_dir} 中未找到检查点")
    
    # 选择最新的检查点
    latest_checkpoint = max(checkpoints, key=lambda x: int(x.name.split('-')[1]))
    return str(latest_checkpoint)

def main():
    """主函数"""
    
    print("=== ms-swift 批量推理示例 ===")
    
    # 检查是否安装了 ms-swift
    try:
        subprocess.run(["swift", "--version"], check=True, capture_output=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("错误: 未找到 swift 命令，请先安装 ms-swift")
        sys.exit(1)
    
    # 获取检查点路径
    if len(sys.argv) > 1:
        checkpoint_path = sys.argv[1]
    else:
        # 尝试自动查找最新检查点
        try:
            checkpoint_path = find_latest_checkpoint("./output")
            print(f"自动找到检查点: {checkpoint_path}")
        except FileNotFoundError as e:
            print(f"错误: {e}")
            print("用法: python batch_inference.py [checkpoint_path]")
            sys.exit(1)
    
    # 验证检查点存在
    if not os.path.exists(checkpoint_path):
        print(f"错误: 检查点不存在: {checkpoint_path}")
        sys.exit(1)
    
    while True:
        print("\n请选择推理模式:")
        print("1. 批量推理")
        print("2. 交互式推理")
        print("3. 退出")
        
        choice = input("请输入选择 (1-3): ").strip()
        
        if choice == '1':
            # 批量推理
            test_file = create_test_data()
            results_file = run_batch_inference(checkpoint_path, test_file)
            
            if results_file:
                analyze_results(results_file)
        
        elif choice == '2':
            # 交互式推理
            interactive_inference(checkpoint_path)
        
        elif choice == '3':
            print("退出程序")
            break
        
        else:
            print("无效选择，请重新输入")

if __name__ == "__main__":
    main()