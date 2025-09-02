#!/usr/bin/env python3
"""
混合深度研究框架演示脚本
运行此脚本查看框架的完整功能演示
"""

import asyncio
import sys
import time
from hybrid_research_framework import HybridResearchFramework, demo_hybrid_research
from advanced_example import advanced_demo, domain_specific_research_demo, parallel_research_demo

def print_banner():
    """打印欢迎横幅"""
    banner = """
╔══════════════════════════════════════════════════════════════╗
║              混合深度研究框架 (HDRF)                          ║
║         Hybrid Deep Research Framework                       ║
║                                                              ║
║  🎯 Plan-Execution (宏观规划) + ReAct-Agent (微观执行)        ║
║  🤝 多Agent协作 + 🧠 智能推理 + ⚡ 并行处理                  ║
╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def print_menu():
    """打印演示菜单"""
    menu = """
请选择演示模式:

1. 🚀 基础演示 - 展示核心功能和工作流程
2. 🧠 高级演示 - LLM集成和复杂推理
3. 🔬 领域特定研究 - 专业化Agent协作
4. ⚡ 并行研究演示 - 多任务并行处理
5. 🎮 交互式研究 - 自定义研究目标
6. 📊 性能基准测试 - 框架性能评估
0. 退出

请输入选项 (0-6): """
    return input(menu).strip()

async def interactive_research():
    """交互式研究模式"""
    print("🎮 交互式研究模式")
    print("=" * 50)
    
    framework = HybridResearchFramework()
    
    while True:
        print("\n请输入您的研究目标 (输入 'quit' 退出):")
        objective = input("🎯 研究目标: ").strip()
        
        if objective.lower() == 'quit':
            break
        
        if not objective:
            print("❌ 请输入有效的研究目标")
            continue
        
        print(f"\n🔍 开始研究: {objective}")
        print("-" * 60)
        
        try:
            start_time = time.time()
            result = await framework.conduct_research(objective)
            end_time = time.time()
            
            print(f"\n✅ 研究完成!")
            print(f"   📋 计划ID: {result['plan'].id}")
            print(f"   📊 任务数量: {len(result['plan'].tasks)}")
            print(f"   🎯 成功率: {result['execution_report']['success_rate']:.1%}")
            print(f"   ⏱️  实际耗时: {end_time - start_time:.1f}秒")
            
            # 显示详细结果
            show_details = input("\n是否显示详细结果? (y/n): ").strip().lower()
            if show_details == 'y':
                print("\n📋 任务详情:")
                for task in result['plan'].tasks:
                    status_emoji = "✅" if task.status.value == "completed" else "❌"
                    print(f"   {status_emoji} {task.description}")
                
                print(f"\n📊 执行报告:")
                report = result['execution_report']
                print(f"   总任务数: {report['total_tasks']}")
                print(f"   完成任务: {report['completed_tasks']}")
                print(f"   失败任务: {report['failed_tasks']}")
                print(f"   执行时长: {report['duration_minutes']:.1f}分钟")
        
        except Exception as e:
            print(f"❌ 研究失败: {e}")
        
        print("\n" + "=" * 60)

async def performance_benchmark():
    """性能基准测试"""
    print("📊 性能基准测试")
    print("=" * 50)
    
    framework = HybridResearchFramework()
    
    # 测试不同复杂度的研究任务
    test_cases = [
        ("简单", "分析Python编程语言的特点"),
        ("中等", "研究机器学习在图像识别领域的应用现状和发展趋势"),
        ("复杂", "综合分析人工智能技术在医疗、金融、教育三个领域的应用现状、技术挑战、发展机遇和未来前景")
    ]
    
    benchmark_results = []
    
    for complexity, objective in test_cases:
        print(f"\n🧪 测试 {complexity} 任务: {objective[:40]}...")
        
        start_time = time.time()
        try:
            result = await framework.conduct_research(objective)
            end_time = time.time()
            
            benchmark_results.append({
                "complexity": complexity,
                "objective": objective,
                "success": True,
                "duration": end_time - start_time,
                "tasks_count": len(result['plan'].tasks),
                "success_rate": result['execution_report']['success_rate']
            })
            
            print(f"   ✅ 完成 - {end_time - start_time:.1f}秒")
            
        except Exception as e:
            benchmark_results.append({
                "complexity": complexity,
                "objective": objective,
                "success": False,
                "error": str(e),
                "duration": time.time() - start_time
            })
            print(f"   ❌ 失败 - {e}")
    
    # 生成基准报告
    print("\n📈 基准测试报告:")
    print("-" * 50)
    
    for result in benchmark_results:
        if result["success"]:
            print(f"📋 {result['complexity']:6} | ⏱️  {result['duration']:6.1f}s | 🎯 {result['success_rate']:6.1%} | 📊 {result['tasks_count']}个任务")
        else:
            print(f"📋 {result['complexity']:6} | ❌ 失败: {result['error']}")
    
    # 性能统计
    successful_tests = [r for r in benchmark_results if r["success"]]
    if successful_tests:
        avg_duration = sum(r["duration"] for r in successful_tests) / len(successful_tests)
        avg_success_rate = sum(r["success_rate"] for r in successful_tests) / len(successful_tests)
        
        print(f"\n📊 总体性能:")
        print(f"   成功测试: {len(successful_tests)}/{len(benchmark_results)}")
        print(f"   平均耗时: {avg_duration:.1f}秒")
        print(f"   平均成功率: {avg_success_rate:.1%}")

async def main():
    """主函数"""
    print_banner()
    
    while True:
        choice = print_menu()
        
        if choice == '0':
            print("👋 感谢使用混合深度研究框架!")
            break
        elif choice == '1':
            print("\n" + "="*60)
            await demo_hybrid_research()
        elif choice == '2':
            print("\n" + "="*60)
            await advanced_demo()
        elif choice == '3':
            print("\n" + "="*60)
            await domain_specific_research_demo()
        elif choice == '4':
            print("\n" + "="*60)
            await parallel_research_demo()
        elif choice == '5':
            print("\n" + "="*60)
            await interactive_research()
        elif choice == '6':
            print("\n" + "="*60)
            await performance_benchmark()
        else:
            print("❌ 无效选项，请重新选择")
        
        if choice != '0':
            input("\n按回车键继续...")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 程序被用户中断，再见!")
    except Exception as e:
        print(f"\n❌ 程序运行出错: {e}")
        sys.exit(1)