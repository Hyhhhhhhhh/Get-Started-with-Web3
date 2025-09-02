#!/usr/bin/env python3
"""
简单测试脚本 - 验证混合研究框架
"""

import asyncio
import sys
import os

# 确保可以导入模块
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """测试模块导入"""
    try:
        from hybrid_research_framework import (
            HybridResearchFramework, Task, Plan, TaskStatus, 
            PlannerAgent, ReactExecutorAgent, MultiAgentCoordinator
        )
        print("✅ 核心模块导入成功")
        return True
    except ImportError as e:
        print(f"❌ 模块导入失败: {e}")
        return False

async def test_basic_functionality():
    """测试基本功能"""
    try:
        from hybrid_research_framework import HybridResearchFramework
        
        print("🧪 测试基本功能...")
        
        # 创建框架
        framework = HybridResearchFramework()
        print("✅ 框架创建成功")
        
        # 检查状态
        status = framework.get_framework_status()
        print(f"✅ 框架状态检查成功，注册了 {status['registered_agents']} 个Agent")
        
        # 创建简单任务
        print("🔍 执行简单研究任务...")
        result = await framework.conduct_research("测试研究：Python编程语言特点")
        
        print("✅ 研究任务执行成功!")
        print(f"   计划任务数: {len(result['plan'].tasks)}")
        print(f"   执行成功率: {result['execution_report']['success_rate']:.1%}")
        
        return True
        
    except Exception as e:
        print(f"❌ 功能测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主测试函数"""
    print("🚀 混合深度研究框架 - 简单测试")
    print("=" * 50)
    
    # 测试导入
    if not test_imports():
        sys.exit(1)
    
    # 测试异步功能
    try:
        success = asyncio.run(test_basic_functionality())
        if success:
            print("\n🎉 所有测试通过!")
            print("\n📚 使用指南:")
            print("   • 基础演示: python3 hybrid_research_framework.py")
            print("   • 高级功能: python3 advanced_example.py") 
            print("   • 集成示例: python3 integration_examples.py")
            print("   • 完整演示: python3 run_demo.py")
        else:
            print("\n❌ 测试失败")
            sys.exit(1)
    except Exception as e:
        print(f"\n❌ 测试异常: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()