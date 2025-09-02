#!/usr/bin/env python3
"""
简化演示脚本 - 展示混合研究框架的核心功能
"""

import asyncio
from hybrid_research_framework import HybridResearchFramework

async def main():
    print("🌟 混合深度研究框架演示")
    print("=" * 50)
    print()
    
    # 创建框架
    print("1️⃣ 初始化框架...")
    framework = HybridResearchFramework()
    
    # 显示框架状态
    status = framework.get_framework_status()
    print(f"✅ 框架初始化完成，注册了 {status['registered_agents']} 个Agent")
    print()
    
    # 执行研究任务
    research_topics = [
        "分析Python编程语言的主要特点和优势",
        "研究机器学习在图像识别中的应用",
        "探讨可持续发展技术的创新方向"
    ]
    
    for i, topic in enumerate(research_topics, 1):
        print(f"2️⃣.{i} 执行研究: {topic}")
        print("-" * 60)
        
        try:
            # 执行研究
            result = await framework.conduct_research(topic)
            
            # 显示结果
            plan = result['plan']
            report = result['execution_report']
            
            print(f"✅ 研究完成!")
            print(f"   📋 计划: {plan.id}")
            print(f"   📊 任务数: {len(plan.tasks)}")
            print(f"   🎯 成功率: {report['success_rate']:.1%}")
            print(f"   ⏱️  耗时: {report['duration_minutes']:.1f}分钟")
            
            # 显示任务详情
            print(f"   📝 任务详情:")
            for j, task in enumerate(plan.tasks, 1):
                status_icon = "✅" if task.status.value == "completed" else "❌"
                print(f"      {j}. {status_icon} {task.description}")
            
        except Exception as e:
            print(f"❌ 研究失败: {e}")
        
        print()
    
    # 显示最终统计
    final_status = framework.get_framework_status()
    print("3️⃣ 最终统计")
    print("-" * 30)
    print(f"📊 完成研究: {final_status['completed_research']} 项")
    print(f"🤖 Agent性能:")
    
    for agent_id, details in final_status['agent_details'].items():
        metrics = details['performance']
        print(f"   - {agent_id}: 完成 {metrics['tasks_completed']} 个任务")
    
    print("\n🎉 演示完成!")
    print("\n📖 了解更多:")
    print("   • 详细文档: cat README.md")
    print("   • 使用指南: cat USAGE_GUIDE.md")
    print("   • 高级功能: python3 advanced_example.py")
    print("   • 集成示例: python3 integration_examples.py")

if __name__ == "__main__":
    asyncio.run(main())