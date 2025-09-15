#!/usr/bin/env python3
"""
ms-swift 模型部署示例
这个脚本展示如何部署微调后的模型为 HTTP 服务
"""

import json
import os
import subprocess
import sys
import time
import requests
from pathlib import Path
from typing import Dict, Any, Optional

class SwiftDeployment:
    """ms-swift 部署管理类"""
    
    def __init__(self, checkpoint_path: str, port: int = 8000, host: str = "0.0.0.0"):
        self.checkpoint_path = checkpoint_path
        self.port = port
        self.host = host
        self.process = None
        self.base_url = f"http://{host if host != '0.0.0.0' else 'localhost'}:{port}"
    
    def start_server(self):
        """启动推理服务器"""
        
        print(f"启动推理服务器...")
        print(f"检查点: {self.checkpoint_path}")
        print(f"服务地址: {self.base_url}")
        
        # 构建部署命令
        cmd = [
            "swift", "deploy",
            "--adapters", self.checkpoint_path,
            "--port", str(self.port),
            "--host", self.host,
        ]
        
        # 设置环境变量
        env = os.environ.copy()
        env["CUDA_VISIBLE_DEVICES"] = "0"
        
        try:
            # 启动服务器进程
            self.process = subprocess.Popen(
                cmd, 
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            # 等待服务器启动
            print("等待服务器启动...")
            self.wait_for_server()
            
            print(f"服务器已启动！访问地址: {self.base_url}")
            return True
            
        except Exception as e:
            print(f"启动服务器失败: {e}")
            return False
    
    def wait_for_server(self, timeout: int = 60):
        """等待服务器启动"""
        
        start_time = time.time()
        while time.time() - start_time < timeout:
            try:
                response = requests.get(f"{self.base_url}/v1/models", timeout=5)
                if response.status_code == 200:
                    return True
            except requests.exceptions.RequestException:
                pass
            
            time.sleep(2)
        
        raise TimeoutError("服务器启动超时")
    
    def stop_server(self):
        """停止服务器"""
        
        if self.process:
            print("正在停止服务器...")
            self.process.terminate()
            self.process.wait()
            print("服务器已停止")
    
    def chat(self, message: str, **kwargs) -> Optional[str]:
        """发送聊天请求"""
        
        payload = {
            "model": "default",
            "messages": [{"role": "user", "content": message}],
            "temperature": kwargs.get("temperature", 0.7),
            "max_tokens": kwargs.get("max_tokens", 1024),
            "stream": False
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/v1/chat/completions",
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            else:
                print(f"请求失败: {response.status_code} - {response.text}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"请求错误: {e}")
            return None
    
    def batch_chat(self, messages: list) -> list:
        """批量聊天"""
        
        results = []
        for i, message in enumerate(messages):
            print(f"处理消息 {i+1}/{len(messages)}: {message[:50]}...")
            response = self.chat(message)
            results.append({
                "input": message,
                "output": response
            })
            time.sleep(0.1)  # 避免请求过快
        
        return results

def interactive_chat(deployment: SwiftDeployment):
    """交互式聊天"""
    
    print("\n=== 交互式聊天 ===")
    print("输入 'quit' 或 'exit' 退出")
    print("输入 '/help' 查看帮助")
    
    while True:
        try:
            user_input = input("\n用户: ").strip()
            
            if user_input.lower() in ['quit', 'exit']:
                break
            
            if user_input == '/help':
                print("""
可用命令:
- /help: 显示帮助
- /temp <value>: 设置温度参数 (0.0-2.0)
- /max <value>: 设置最大生成长度
- quit/exit: 退出聊天
                """)
                continue
            
            if user_input.startswith('/temp '):
                try:
                    temp = float(user_input.split()[1])
                    print(f"温度设置为: {temp}")
                except:
                    print("温度参数格式错误")
                continue
            
            if user_input.startswith('/max '):
                try:
                    max_tokens = int(user_input.split()[1])
                    print(f"最大长度设置为: {max_tokens}")
                except:
                    print("最大长度格式错误")
                continue
            
            if not user_input:
                continue
            
            # 发送消息
            print("AI: ", end="", flush=True)
            response = deployment.chat(user_input)
            
            if response:
                print(response)
            else:
                print("抱歉，获取响应失败")
                
        except KeyboardInterrupt:
            print("\n\n退出聊天")
            break

def batch_test(deployment: SwiftDeployment):
    """批量测试"""
    
    test_messages = [
        "你好，请介绍一下你自己",
        "什么是人工智能？",
        "请写一个Python函数计算阶乘",
        "解释一下机器学习和深度学习的区别",
        "推荐几本关于编程的书籍"
    ]
    
    print(f"\n=== 批量测试 ({len(test_messages)} 个问题) ===")
    
    results = deployment.batch_chat(test_messages)
    
    # 保存结果
    output_file = "batch_test_results.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    print(f"\n测试完成！结果已保存到: {output_file}")
    
    # 显示结果摘要
    for i, result in enumerate(results):
        print(f"\n--- 测试 {i+1} ---")
        print(f"问题: {result['input']}")
        print(f"回答: {result['output'][:100]}...")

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
    
    print("=== ms-swift 模型部署示例 ===")
    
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
            print("用法: python deploy_server.py [checkpoint_path]")
            sys.exit(1)
    
    # 验证检查点存在
    if not os.path.exists(checkpoint_path):
        print(f"错误: 检查点不存在: {checkpoint_path}")
        sys.exit(1)
    
    # 创建部署对象
    deployment = SwiftDeployment(checkpoint_path)
    
    try:
        # 启动服务器
        if not deployment.start_server():
            sys.exit(1)
        
        while True:
            print("\n请选择操作:")
            print("1. 交互式聊天")
            print("2. 批量测试")
            print("3. API 信息")
            print("4. 退出")
            
            choice = input("请输入选择 (1-4): ").strip()
            
            if choice == '1':
                interactive_chat(deployment)
            
            elif choice == '2':
                batch_test(deployment)
            
            elif choice == '3':
                print(f"\nAPI 信息:")
                print(f"服务地址: {deployment.base_url}")
                print(f"聊天接口: {deployment.base_url}/v1/chat/completions")
                print(f"模型列表: {deployment.base_url}/v1/models")
                print(f"\n示例 curl 命令:")
                print(f"""curl -X POST "{deployment.base_url}/v1/chat/completions" \\
     -H "Content-Type: application/json" \\
     -d '{{
       "model": "default",
       "messages": [{{"role": "user", "content": "你好"}}],
       "temperature": 0.7
     }}'""")
            
            elif choice == '4':
                break
            
            else:
                print("无效选择，请重新输入")
    
    finally:
        # 停止服务器
        deployment.stop_server()

if __name__ == "__main__":
    main()