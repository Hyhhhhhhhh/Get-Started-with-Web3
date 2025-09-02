"""
混合深度研究框架高级使用示例
展示如何创建自定义Agent和复杂研究流程
"""

import asyncio
from hybrid_research_framework import (
    HybridResearchFramework, ReactExecutorAgent, BaseAgent, AgentType, Task, TaskStatus
)
from datetime import datetime
from typing import Dict, Any, List

class LLMIntegratedAgent(ReactExecutorAgent):
    """集成大语言模型的高级Agent"""
    
    def __init__(self, agent_id: str, model_name: str = "gpt-4"):
        super().__init__(agent_id, ["llm_reasoning", "text_generation", "knowledge_synthesis"])
        self.model_name = model_name
        self.conversation_history = []
    
    async def _reasoning_phase(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """增强的推理阶段，集成LLM推理"""
        task = context["task"]
        observations = context["observations"]
        
        # 构建推理提示
        reasoning_prompt = self._build_reasoning_prompt(task, observations)
        
        # 模拟LLM推理（实际使用中可以调用真实的LLM API）
        llm_response = await self._simulate_llm_reasoning(reasoning_prompt)
        
        thought = {
            "analysis": llm_response["analysis"],
            "current_progress": len(observations),
            "next_action": llm_response["next_action"],
            "reasoning": llm_response["reasoning"],
            "confidence": llm_response["confidence"],
            "alternative_approaches": llm_response.get("alternatives", [])
        }
        
        return thought
    
    def _build_reasoning_prompt(self, task: Task, observations: List[Dict]) -> str:
        """构建推理提示"""
        prompt = f"""
任务描述: {task.description}
当前进度: {len(observations)}/4 步骤
已有观察: {json.dumps(observations, ensure_ascii=False, indent=2) if observations else "无"}

请分析当前状态并确定下一步最佳行动：
1. 分析当前任务进展
2. 识别关键信息和缺失部分
3. 确定下一步具体行动
4. 评估行动的预期效果
"""
        return prompt
    
    async def _simulate_llm_reasoning(self, prompt: str) -> Dict[str, Any]:
        """模拟LLM推理过程"""
        await asyncio.sleep(0.8)  # 模拟API调用时间
        
        # 这里模拟LLM的响应，实际使用中替换为真实API调用
        return {
            "analysis": "基于当前信息，任务需要进一步的数据收集和分析",
            "next_action": "search_information",
            "reasoning": "缺少关键信息，需要通过搜索获取更多相关数据",
            "confidence": 0.85,
            "alternatives": ["direct_analysis", "expert_consultation"]
        }

class ExpertConsultationAgent(ReactExecutorAgent):
    """专家咨询Agent - 模拟专家知识库查询"""
    
    def __init__(self, agent_id: str, domain_expertise: List[str]):
        super().__init__(agent_id, ["expert_knowledge", "domain_analysis", "professional_insight"])
        self.domain_expertise = domain_expertise
        self.knowledge_base = self._initialize_knowledge_base()
    
    def _initialize_knowledge_base(self) -> Dict[str, List[str]]:
        """初始化专家知识库"""
        return {
            "AI": [
                "大模型技术发展趋势",
                "机器学习算法优化",
                "AI伦理和安全问题",
                "产业应用案例分析"
            ],
            "医疗": [
                "精准医疗技术进展",
                "医疗AI应用现状",
                "药物研发创新",
                "医疗数据隐私保护"
            ],
            "量子计算": [
                "量子算法发展",
                "量子硬件技术",
                "量子通信安全",
                "商业化应用前景"
            ]
        }
    
    async def _search_information(self, task: Task) -> Dict[str, Any]:
        """基于专家知识的信息搜索"""
        relevant_domains = [domain for domain in self.domain_expertise 
                          if any(keyword in task.description for keyword in domain.split())]
        
        expert_insights = []
        for domain in relevant_domains:
            if domain in self.knowledge_base:
                expert_insights.extend(self.knowledge_base[domain])
        
        return {
            "action": "expert_consultation",
            "domains_consulted": relevant_domains,
            "expert_insights": expert_insights,
            "confidence_level": 0.9,
            "recommendation": "建议结合最新研究文献进行验证"
        }

class ResearchOrchestrator:
    """研究编排器 - 管理复杂的多阶段研究流程"""
    
    def __init__(self, framework: HybridResearchFramework):
        self.framework = framework
        self.research_templates = self._load_research_templates()
    
    def _load_research_templates(self) -> Dict[str, Dict]:
        """加载研究模板"""
        return {
            "technology_analysis": {
                "phases": [
                    "技术现状调研",
                    "发展趋势分析", 
                    "应用场景评估",
                    "未来前景预测"
                ],
                "required_agents": ["researcher", "analyzer", "expert"],
                "deliverables": ["技术报告", "趋势图表", "应用案例"]
            },
            "market_research": {
                "phases": [
                    "市场规模分析",
                    "竞争格局研究",
                    "用户需求调研",
                    "商业模式分析"
                ],
                "required_agents": ["researcher", "analyzer", "synthesizer"],
                "deliverables": ["市场报告", "竞争分析", "商业建议"]
            },
            "academic_research": {
                "phases": [
                    "文献综述",
                    "理论分析",
                    "实证研究",
                    "结论总结"
                ],
                "required_agents": ["researcher", "analyzer", "expert"],
                "deliverables": ["学术论文", "数据分析", "理论贡献"]
            }
        }
    
    async def conduct_structured_research(self, research_type: str, objective: str) -> Dict[str, Any]:
        """执行结构化研究"""
        if research_type not in self.research_templates:
            raise ValueError(f"不支持的研究类型: {research_type}")
        
        template = self.research_templates[research_type]
        print(f"🎯 使用 {research_type} 模板进行研究")
        print(f"📋 研究阶段: {' → '.join(template['phases'])}")
        print()
        
        # 为每个阶段创建详细的研究任务
        phase_results = []
        for i, phase in enumerate(template["phases"]):
            phase_objective = f"{phase}: {objective}"
            print(f"📍 第{i+1}阶段: {phase}")
            
            result = await self.framework.conduct_research(phase_objective)
            phase_results.append({
                "phase": phase,
                "result": result,
                "duration": result["execution_report"]["duration_minutes"]
            })
            
            print(f"   ✅ 完成，耗时: {result['execution_report']['duration_minutes']:.1f}分钟")
            print()
        
        # 生成综合报告
        comprehensive_report = self._generate_comprehensive_report(
            research_type, objective, phase_results, template
        )
        
        return comprehensive_report
    
    def _generate_comprehensive_report(self, research_type: str, objective: str, 
                                     phase_results: List[Dict], template: Dict) -> Dict[str, Any]:
        """生成综合研究报告"""
        total_duration = sum(phase["duration"] for phase in phase_results)
        
        return {
            "research_type": research_type,
            "objective": objective,
            "template_used": template,
            "phase_results": phase_results,
            "summary": {
                "total_phases": len(phase_results),
                "total_duration_minutes": total_duration,
                "success_rate": len([p for p in phase_results if p["result"]["execution_report"]["success_rate"] > 0.8]) / len(phase_results),
                "deliverables_generated": template["deliverables"]
            },
            "recommendations": [
                "基于研究结果的建议1",
                "基于研究结果的建议2", 
                "基于研究结果的建议3"
            ],
            "generated_at": datetime.now().isoformat()
        }

async def advanced_demo():
    """高级演示：展示完整的研究流程"""
    print("🚀 混合深度研究框架 - 高级演示")
    print("=" * 60)
    
    # 创建框架和编排器
    framework = HybridResearchFramework()
    orchestrator = ResearchOrchestrator(framework)
    
    # 添加专业化Agent
    llm_agent = LLMIntegratedAgent("llm_agent_001", "gpt-4")
    expert_agent = ExpertConsultationAgent("expert_001", ["AI", "医疗", "量子计算"])
    
    framework.add_custom_agent(llm_agent)
    framework.add_custom_agent(expert_agent)
    
    print(f"📊 框架初始化完成，共注册 {len(framework.coordinator.agents)} 个Agent")
    print()
    
    # 执行不同类型的结构化研究
    research_scenarios = [
        ("technology_analysis", "2024年大语言模型技术发展现状与未来趋势"),
        ("market_research", "AI医疗诊断市场的商业机会和挑战"),
        ("academic_research", "量子机器学习算法的理论基础和实现方法")
    ]
    
    all_reports = []
    
    for research_type, objective in research_scenarios:
        print(f"🔬 开始 {research_type} 类型研究")
        print(f"🎯 研究目标: {objective}")
        print("-" * 60)
        
        try:
            report = await orchestrator.conduct_structured_research(research_type, objective)
            all_reports.append(report)
            
            print(f"📊 研究报告生成完成:")
            print(f"   总阶段: {report['summary']['total_phases']}")
            print(f"   总耗时: {report['summary']['total_duration_minutes']:.1f}分钟")
            print(f"   成功率: {report['summary']['success_rate']:.1%}")
            print(f"   交付物: {', '.join(report['summary']['deliverables_generated'])}")
            print()
            
        except Exception as e:
            print(f"❌ 研究失败: {e}")
            print()
    
    # 生成元分析报告
    meta_analysis = generate_meta_analysis(all_reports)
    print("🎯 元分析报告:")
    print(f"   完成研究项目: {meta_analysis['total_projects']}")
    print(f"   平均成功率: {meta_analysis['average_success_rate']:.1%}")
    print(f"   总研究时长: {meta_analysis['total_duration_hours']:.1f}小时")
    print(f"   最高效研究类型: {meta_analysis['most_efficient_type']}")

def generate_meta_analysis(reports: List[Dict[str, Any]]) -> Dict[str, Any]:
    """生成元分析报告"""
    if not reports:
        return {}
    
    total_duration = sum(r["summary"]["total_duration_minutes"] for r in reports)
    success_rates = [r["summary"]["success_rate"] for r in reports]
    
    # 找出最高效的研究类型
    efficiency_scores = {}
    for report in reports:
        research_type = report["research_type"]
        efficiency = report["summary"]["success_rate"] / (report["summary"]["total_duration_minutes"] / 60)
        efficiency_scores[research_type] = efficiency
    
    most_efficient = max(efficiency_scores.items(), key=lambda x: x[1])[0] if efficiency_scores else "N/A"
    
    return {
        "total_projects": len(reports),
        "average_success_rate": sum(success_rates) / len(success_rates),
        "total_duration_hours": total_duration / 60,
        "most_efficient_type": most_efficient,
        "research_types_analyzed": [r["research_type"] for r in reports]
    }

class CustomResearchAgent(ReactExecutorAgent):
    """自定义研究Agent示例"""
    
    def __init__(self, agent_id: str, research_domain: str):
        super().__init__(agent_id, [f"{research_domain}_research", "specialized_analysis"])
        self.research_domain = research_domain
        self.specialized_tools = self._get_domain_tools()
    
    def _get_domain_tools(self) -> List[str]:
        """获取领域专用工具"""
        domain_tools = {
            "生物医学": ["pubmed_search", "protein_analysis", "clinical_data"],
            "金融科技": ["market_data", "risk_analysis", "regulatory_check"],
            "环境科学": ["climate_data", "pollution_monitoring", "sustainability_metrics"],
            "社会科学": ["survey_tools", "demographic_analysis", "behavior_modeling"]
        }
        return domain_tools.get(self.research_domain, ["general_search", "basic_analysis"])
    
    async def _search_information(self, task: Task) -> Dict[str, Any]:
        """领域特化的信息搜索"""
        return {
            "action": "specialized_search",
            "domain": self.research_domain,
            "tools_used": self.specialized_tools,
            "search_results": [
                {
                    "source": f"{self.research_domain}专业数据库",
                    "content": f"领域特定的研究内容 - {task.description}",
                    "reliability": 0.95,
                    "domain_relevance": 0.98
                }
            ],
            "domain_insights": [
                f"{self.research_domain}领域的专业洞察1",
                f"{self.research_domain}领域的专业洞察2"
            ]
        }

async def domain_specific_research_demo():
    """领域特定研究演示"""
    print("🧬 领域特定研究演示")
    print("=" * 50)
    
    framework = HybridResearchFramework()
    
    # 创建领域专门的Agent
    bio_agent = CustomResearchAgent("bio_researcher_001", "生物医学")
    fintech_agent = CustomResearchAgent("fintech_researcher_001", "金融科技")
    env_agent = CustomResearchAgent("env_researcher_001", "环境科学")
    
    framework.add_custom_agent(bio_agent)
    framework.add_custom_agent(fintech_agent)
    framework.add_custom_agent(env_agent)
    
    # 执行跨领域研究
    cross_domain_objective = "分析AI技术在生物医学、金融科技和环境科学领域的应用现状和发展潜力"
    
    print(f"🎯 跨领域研究目标: {cross_domain_objective}")
    print()
    
    result = await framework.conduct_research(cross_domain_objective)
    
    print("📊 跨领域研究完成!")
    print(f"   执行计划: {result['plan'].id}")
    print(f"   任务完成率: {result['execution_report']['success_rate']:.1%}")
    print(f"   参与Agent: {len(result['execution_report']['detailed_results'])} 个")
    print()
    
    # 显示Agent协作情况
    coordination_summary = analyze_agent_coordination(framework.coordinator.coordination_history)
    print("🤝 Agent协作分析:")
    for agent_id, stats in coordination_summary.items():
        print(f"   {agent_id}: 完成{stats['completed']}个任务, 成功率{stats['success_rate']:.1%}")

def analyze_agent_coordination(coordination_history: List[Dict[str, Any]]) -> Dict[str, Dict]:
    """分析Agent协作情况"""
    agent_stats = {}
    
    for record in coordination_history:
        agent_id = record["agent_id"]
        if agent_id not in agent_stats:
            agent_stats[agent_id] = {"completed": 0, "failed": 0}
        
        if record["success"]:
            agent_stats[agent_id]["completed"] += 1
        else:
            agent_stats[agent_id]["failed"] += 1
    
    # 计算成功率
    for agent_id, stats in agent_stats.items():
        total = stats["completed"] + stats["failed"]
        stats["success_rate"] = (stats["completed"] / total * 100) if total > 0 else 0
    
    return agent_stats

async def parallel_research_demo():
    """并行研究演示"""
    print("⚡ 并行研究演示")
    print("=" * 40)
    
    framework = HybridResearchFramework()
    
    # 创建多个研究任务
    research_tasks = [
        "AI在教育领域的创新应用分析",
        "区块链技术在供应链管理中的应用研究", 
        "可再生能源技术的成本效益分析"
    ]
    
    print(f"🔄 并行执行 {len(research_tasks)} 个研究任务")
    
    # 并行执行多个研究
    start_time = datetime.now()
    
    parallel_tasks = [
        framework.conduct_research(objective) 
        for objective in research_tasks
    ]
    
    results = await asyncio.gather(*parallel_tasks)
    
    end_time = datetime.now()
    total_time = (end_time - start_time).total_seconds() / 60
    
    print(f"⏱️  并行研究完成，总耗时: {total_time:.1f}分钟")
    print(f"📈 平均每个研究: {total_time/len(research_tasks):.1f}分钟")
    print()
    
    for i, (objective, result) in enumerate(zip(research_tasks, results)):
        print(f"📋 研究{i+1}: {objective[:30]}...")
        print(f"   成功率: {result['execution_report']['success_rate']:.1%}")
        print(f"   任务数: {len(result['plan'].tasks)}")

if __name__ == "__main__":
    async def main():
        print("🌟 混合深度研究框架 - 完整演示")
        print("=" * 70)
        print()
        
        # 基础演示
        from hybrid_research_framework import demo_hybrid_research
        await demo_hybrid_research()
        
        print("\n" + "=" * 70)
        
        # 高级演示
        await advanced_demo()
        
        print("\n" + "=" * 70)
        
        # 领域特定研究演示
        await domain_specific_research_demo()
        
        print("\n" + "=" * 70)
        
        # 并行研究演示
        await parallel_research_demo()
        
        print("\n🎉 所有演示完成!")
    
    asyncio.run(main())