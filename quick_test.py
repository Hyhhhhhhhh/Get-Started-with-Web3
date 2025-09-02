#!/usr/bin/env python3
"""
快速测试脚本 - 验证混合研究框架的基本功能
"""

import asyncio
import sys
import os

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from hybrid_research_framework import HybridResearchFramework

async def quick_test():
    """快速功能测试"""
    print("🧪 混合深度研究框架 - 快速测试")
    print("=" * 50)
    
    try:
        # 创建框架实例
        framework = HybridResearchFramework()
        print("✅ 框架初始化成功")
        
        # 检查Agent注册情况
        status = framework.get_framework_status()
        print(f"✅ 注册了 {status['registered_agents']} 个Agent")
        
        # 执行一个简单的研究任务
        print("\n🔍 执行测试研究任务...")
        objective = "分析Python编程语言的主要特点和应用领域"
        
        result = await framework.conduct_research(objective)
        
        print("✅ 研究任务执行成功!")
        print(f"   📋 计划ID: {result['plan'].id}")
        print(f"   📊 任务数量: {len(result['plan'].tasks)}")
        print(f"   🎯 成功率: {result['execution_report']['success_rate']:.1%}")
        print(f"   ⏱️  执行时长: {result['execution_report']['duration_minutes']:.1f}分钟")
        
        print("\n📋 执行的任务:")
        for i, task in enumerate(result['plan'].tasks, 1):
            status_icon = "✅" if task.status.value == "completed" else "❌"
            print(f"   {i}. {status_icon} {task.description}")
        
        print("\n🎉 框架功能验证完成!")
        return True
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_framework_components():
    """测试框架组件"""
    print("\n🔧 组件测试")
    print("-" * 30)
    
    try:
        from hybrid_research_framework import (
            Task, Plan, TaskStatus, AgentType, 
            PlannerAgent, ReactExecutorAgent, MultiAgentCoordinator
        )
        
        # 测试基础数据结构
        task = Task("test_001", "测试任务")
        print(f"✅ Task创建成功: {task.id}")
        
        # 测试Agent
        planner = PlannerAgent()
        print(f"✅ PlannerAgent创建成功: {planner.agent_id}")
        
        executor = ReactExecutorAgent("executor_001", ["test"])
        print(f"✅ ReactExecutorAgent创建成功: {executor.agent_id}")
        
        # 测试协调器
        coordinator = MultiAgentCoordinator()
        coordinator.register_agent(planner)
        coordinator.register_agent(executor)
        print(f"✅ MultiAgentCoordinator创建成功，注册了 {len(coordinator.agents)} 个Agent")
        
        return True
        
    except Exception as e:
        print(f"❌ 组件测试失败: {e}")
        return False

if __name__ == "__main__":
    print("🚀 开始快速测试...")
    
    # 测试组件
    component_test_success = test_framework_components()
    
    if component_test_success:
        # 测试异步功能
        try:
            async_test_success = asyncio.run(quick_test())
            
            if async_test_success:
                print("\n🎊 所有测试通过!")
                print("\n📖 使用说明:")
                print("   1. 运行 'python3 run_demo.py' 查看完整演示")
                print("   2. 运行 'python3 advanced_example.py' 查看高级功能")
                print("   3. 运行 'python3 integration_examples.py' 查看集成示例")
                print("\n🔗 更多信息请查看 README.md")
            else:
                print("\n❌ 异步测试失败")
                sys.exit(1)
                
        except Exception as e:
            print(f"\n❌ 异步测试异常: {e}")
            sys.exit(1)
    else:
        print("\n❌ 组件测试失败")
        sys.exit(1)