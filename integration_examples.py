"""
集成示例：展示如何将框架与真实的外部服务集成
包括LLM API、搜索引擎、数据库等
"""

import asyncio
import json
import aiohttp
from typing import Dict, Any, List, Optional
from hybrid_research_framework import ReactExecutorAgent, Task
from datetime import datetime

class OpenAIIntegratedAgent(ReactExecutorAgent):
    """集成OpenAI API的Agent"""
    
    def __init__(self, agent_id: str, api_key: str, model: str = "gpt-4"):
        super().__init__(agent_id, ["llm_reasoning", "text_generation", "analysis"])
        self.api_key = api_key
        self.model = model
        self.api_base = "https://api.openai.com/v1"
    
    async def _reasoning_phase(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """使用OpenAI进行推理"""
        task = context["task"]
        observations = context["observations"]
        
        prompt = self._build_reasoning_prompt(task, observations)
        
        try:
            response = await self._call_openai_api(prompt)
            
            # 解析LLM响应
            reasoning_result = self._parse_llm_response(response)
            
            return {
                "analysis": reasoning_result.get("analysis", ""),
                "next_action": reasoning_result.get("next_action", "search_information"),
                "reasoning": reasoning_result.get("reasoning", ""),
                "confidence": reasoning_result.get("confidence", 0.8),
                "llm_response": response
            }
            
        except Exception as e:
            # 降级到默认推理
            return await super()._reasoning_phase(context)
    
    async def _call_openai_api(self, prompt: str) -> Dict[str, Any]:
        """调用OpenAI API"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": "你是一个专业的研究助手，擅长分析任务并制定执行策略。请以JSON格式返回分析结果。"
                },
                {
                    "role": "user", 
                    "content": prompt
                }
            ],
            "temperature": 0.7,
            "max_tokens": 1000
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(f"{self.api_base}/chat/completions", 
                                   headers=headers, json=payload) as response:
                if response.status == 200:
                    return await response.json()
                else:
                    raise Exception(f"OpenAI API调用失败: {response.status}")
    
    def _parse_llm_response(self, response: Dict[str, Any]) -> Dict[str, Any]:
        """解析LLM响应"""
        try:
            content = response["choices"][0]["message"]["content"]
            # 尝试解析JSON响应
            return json.loads(content)
        except (json.JSONDecodeError, KeyError):
            # 如果不是JSON格式，进行文本解析
            return {
                "analysis": content,
                "next_action": "search_information",
                "reasoning": "基于LLM分析结果",
                "confidence": 0.8
            }

class WebSearchIntegratedAgent(ReactExecutorAgent):
    """集成真实网络搜索的Agent"""
    
    def __init__(self, agent_id: str, search_api_key: Optional[str] = None):
        super().__init__(agent_id, ["web_search", "real_time_data", "fact_verification"])
        self.search_api_key = search_api_key
        self.search_engines = ["google", "bing", "duckduckgo"]
    
    async def _search_information(self, task: Task) -> Dict[str, Any]:
        """执行真实的网络搜索"""
        query = self._extract_search_query(task.description)
        
        # 如果有API密钥，使用真实搜索API
        if self.search_api_key:
            search_results = await self._real_web_search(query)
        else:
            # 否则使用模拟搜索
            search_results = await self._simulate_web_search(query)
        
        return {
            "action": "web_search",
            "query": query,
            "results": search_results,
            "search_metadata": {
                "engines_used": self.search_engines,
                "total_results": len(search_results),
                "search_timestamp": datetime.now().isoformat()
            }
        }
    
    def _extract_search_query(self, task_description: str) -> str:
        """从任务描述中提取搜索查询"""
        # 简化的查询提取逻辑
        keywords = []
        
        # 提取关键词
        important_words = ["AI", "人工智能", "机器学习", "深度学习", "技术", "发展", "应用", "趋势"]
        for word in important_words:
            if word in task_description:
                keywords.append(word)
        
        return " ".join(keywords) if keywords else task_description
    
    async def _real_web_search(self, query: str) -> List[Dict[str, Any]]:
        """执行真实的网络搜索（需要API密钥）"""
        # 这里可以集成Google Search API、Bing Search API等
        # 示例代码结构：
        
        # async with aiohttp.ClientSession() as session:
        #     search_url = f"https://api.google.com/customsearch/v1"
        #     params = {
        #         "key": self.search_api_key,
        #         "cx": "your_search_engine_id",
        #         "q": query
        #     }
        #     async with session.get(search_url, params=params) as response:
        #         data = await response.json()
        #         return self._process_search_results(data)
        
        # 目前返回模拟结果
        return await self._simulate_web_search(query)
    
    async def _simulate_web_search(self, query: str) -> List[Dict[str, Any]]:
        """模拟网络搜索结果"""
        await asyncio.sleep(1)  # 模拟搜索延迟
        
        return [
            {
                "title": f"关于{query}的最新研究进展",
                "url": "https://example.com/research1",
                "snippet": f"这是关于{query}的详细研究内容，包含最新的发展动态和技术分析...",
                "relevance": 0.95,
                "source_type": "academic"
            },
            {
                "title": f"{query}在实际应用中的案例分析",
                "url": "https://example.com/case_study",
                "snippet": f"本文分析了{query}在多个行业中的实际应用案例和效果评估...",
                "relevance": 0.88,
                "source_type": "industry_report"
            },
            {
                "title": f"{query}技术发展趋势预测",
                "url": "https://example.com/trends",
                "snippet": f"基于当前技术发展，对{query}未来5年的发展趋势进行预测分析...",
                "relevance": 0.82,
                "source_type": "analysis"
            }
        ]

class DatabaseIntegratedAgent(ReactExecutorAgent):
    """集成数据库查询的Agent"""
    
    def __init__(self, agent_id: str, db_config: Dict[str, str]):
        super().__init__(agent_id, ["database_query", "structured_data", "data_retrieval"])
        self.db_config = db_config
        self.supported_databases = ["postgresql", "mysql", "mongodb", "elasticsearch"]
    
    async def _search_information(self, task: Task) -> Dict[str, Any]:
        """从数据库中搜索信息"""
        query_params = self._extract_query_parameters(task.description)
        
        # 根据数据库类型执行不同的查询
        db_type = self.db_config.get("type", "postgresql")
        
        if db_type in ["postgresql", "mysql"]:
            results = await self._sql_query(query_params)
        elif db_type == "mongodb":
            results = await self._mongodb_query(query_params)
        elif db_type == "elasticsearch":
            results = await self._elasticsearch_query(query_params)
        else:
            results = await self._generic_query(query_params)
        
        return {
            "action": "database_search",
            "database_type": db_type,
            "query_parameters": query_params,
            "results": results,
            "metadata": {
                "records_found": len(results),
                "query_time": 0.5,
                "database_version": self.db_config.get("version", "unknown")
            }
        }
    
    def _extract_query_parameters(self, description: str) -> Dict[str, Any]:
        """从描述中提取查询参数"""
        # 简化的参数提取逻辑
        return {
            "keywords": description.split()[:5],
            "filters": {},
            "limit": 100,
            "sort_by": "relevance"
        }
    
    async def _sql_query(self, params: Dict[str, Any]) -> List[Dict[str, Any]]:
        """执行SQL查询"""
        await asyncio.sleep(0.5)  # 模拟查询时间
        
        # 模拟SQL查询结果
        return [
            {
                "id": i,
                "title": f"数据记录 {i}",
                "content": f"相关内容 {i}",
                "score": 0.9 - i * 0.1,
                "source": "database"
            }
            for i in range(1, 6)
        ]
    
    async def _mongodb_query(self, params: Dict[str, Any]) -> List[Dict[str, Any]]:
        """执行MongoDB查询"""
        await asyncio.sleep(0.3)
        return [{"_id": f"obj_{i}", "data": f"mongo_data_{i}"} for i in range(1, 4)]
    
    async def _elasticsearch_query(self, params: Dict[str, Any]) -> List[Dict[str, Any]]:
        """执行Elasticsearch查询"""
        await asyncio.sleep(0.4)
        return [{"_score": 0.9-i*0.1, "_source": {"content": f"es_result_{i}"}} for i in range(1, 5)]
    
    async def _generic_query(self, params: Dict[str, Any]) -> List[Dict[str, Any]]:
        """通用查询方法"""
        await asyncio.sleep(0.6)
        return [{"generic_result": f"result_{i}"} for i in range(1, 3)]

class APIAggregatorAgent(ReactExecutorAgent):
    """API聚合Agent - 整合多个外部API的数据"""
    
    def __init__(self, agent_id: str, api_configs: Dict[str, Dict]):
        super().__init__(agent_id, ["api_integration", "data_aggregation", "multi_source"])
        self.api_configs = api_configs
        self.supported_apis = list(api_configs.keys())
    
    async def _search_information(self, task: Task) -> Dict[str, Any]:
        """聚合多个API的搜索结果"""
        aggregated_results = {}
        
        # 并行调用多个API
        api_tasks = []
        for api_name, config in self.api_configs.items():
            api_tasks.append(self._call_single_api(api_name, config, task.description))
        
        api_results = await asyncio.gather(*api_tasks, return_exceptions=True)
        
        # 处理API结果
        for i, (api_name, result) in enumerate(zip(self.supported_apis, api_results)):
            if isinstance(result, Exception):
                aggregated_results[api_name] = {"error": str(result), "success": False}
            else:
                aggregated_results[api_name] = {"data": result, "success": True}
        
        # 数据融合和去重
        unified_results = self._unify_api_results(aggregated_results)
        
        return {
            "action": "api_aggregation",
            "apis_called": self.supported_apis,
            "individual_results": aggregated_results,
            "unified_results": unified_results,
            "data_quality_score": self._calculate_data_quality(aggregated_results)
        }
    
    async def _call_single_api(self, api_name: str, config: Dict, query: str) -> Dict[str, Any]:
        """调用单个API"""
        await asyncio.sleep(0.5)  # 模拟API调用时间
        
        # 根据API类型返回不同格式的模拟数据
        if api_name == "news_api":
            return {
                "articles": [
                    {"title": f"新闻标题关于{query}", "content": "新闻内容...", "source": "新闻源"}
                ]
            }
        elif api_name == "academic_api":
            return {
                "papers": [
                    {"title": f"学术论文关于{query}", "abstract": "论文摘要...", "authors": ["作者1", "作者2"]}
                ]
            }
        elif api_name == "market_data_api":
            return {
                "market_data": [
                    {"metric": "市场规模", "value": "100亿美元", "growth_rate": "15%"}
                ]
            }
        else:
            return {"generic_data": f"来自{api_name}的通用数据"}
    
    def _unify_api_results(self, api_results: Dict[str, Dict]) -> List[Dict[str, Any]]:
        """统一不同API的结果格式"""
        unified = []
        
        for api_name, result in api_results.items():
            if result["success"]:
                data = result["data"]
                
                # 将不同格式的数据统一化
                if "articles" in data:
                    for article in data["articles"]:
                        unified.append({
                            "type": "news",
                            "title": article["title"],
                            "content": article["content"],
                            "source": f"{api_name}:{article['source']}",
                            "relevance": 0.8
                        })
                elif "papers" in data:
                    for paper in data["papers"]:
                        unified.append({
                            "type": "academic",
                            "title": paper["title"],
                            "content": paper["abstract"],
                            "source": f"{api_name}:academic",
                            "relevance": 0.9
                        })
                elif "market_data" in data:
                    for item in data["market_data"]:
                        unified.append({
                            "type": "market_data",
                            "title": item["metric"],
                            "content": f"数值: {item['value']}, 增长率: {item.get('growth_rate', 'N/A')}",
                            "source": f"{api_name}:market",
                            "relevance": 0.85
                        })
        
        # 按相关性排序
        return sorted(unified, key=lambda x: x["relevance"], reverse=True)
    
    def _calculate_data_quality(self, api_results: Dict[str, Dict]) -> float:
        """计算数据质量分数"""
        successful_apis = sum(1 for result in api_results.values() if result["success"])
        total_apis = len(api_results)
        
        return successful_apis / total_apis if total_apis > 0 else 0.0

class RealTimeMonitoringAgent(ReactExecutorAgent):
    """实时监控Agent - 监控研究进展和系统状态"""
    
    def __init__(self, agent_id: str):
        super().__init__(agent_id, ["monitoring", "alerting", "performance_tracking"])
        self.monitoring_data = []
        self.alert_thresholds = {
            "task_failure_rate": 0.3,
            "response_time": 10.0,
            "resource_usage": 0.8
        }
    
    async def monitor_research_progress(self, framework) -> Dict[str, Any]:
        """监控研究进展"""
        status = framework.get_framework_status()
        
        monitoring_result = {
            "timestamp": datetime.now().isoformat(),
            "system_health": self._assess_system_health(status),
            "agent_performance": self._analyze_agent_performance(status),
            "resource_usage": self._check_resource_usage(),
            "alerts": self._generate_alerts(status)
        }
        
        self.monitoring_data.append(monitoring_result)
        return monitoring_result
    
    def _assess_system_health(self, status: Dict[str, Any]) -> str:
        """评估系统健康状态"""
        busy_agents = sum(1 for agent in status["agent_details"].values() if agent["is_busy"])
        total_agents = len(status["agent_details"])
        
        if busy_agents / total_agents > 0.8:
            return "high_load"
        elif busy_agents / total_agents > 0.5:
            return "moderate_load"
        else:
            return "healthy"
    
    def _analyze_agent_performance(self, status: Dict[str, Any]) -> Dict[str, float]:
        """分析Agent性能"""
        performance_summary = {}
        
        for agent_id, details in status["agent_details"].items():
            metrics = details["performance"]
            performance_summary[agent_id] = metrics["success_rate"]
        
        return performance_summary
    
    def _check_resource_usage(self) -> Dict[str, float]:
        """检查资源使用情况"""
        # 模拟资源监控
        return {
            "cpu_usage": 0.45,
            "memory_usage": 0.62,
            "network_io": 0.38,
            "disk_io": 0.25
        }
    
    def _generate_alerts(self, status: Dict[str, Any]) -> List[str]:
        """生成告警信息"""
        alerts = []
        
        # 检查Agent性能
        for agent_id, details in status["agent_details"].items():
            success_rate = details["performance"]["success_rate"]
            if success_rate < self.alert_thresholds["task_failure_rate"]:
                alerts.append(f"Agent {agent_id} 成功率过低: {success_rate:.1%}")
        
        return alerts

async def integration_demo():
    """集成演示"""
    print("🔗 外部服务集成演示")
    print("=" * 50)
    
    from hybrid_research_framework import HybridResearchFramework
    
    framework = HybridResearchFramework()
    
    # 注意：实际使用时需要提供真实的API密钥
    # openai_agent = OpenAIIntegratedAgent("openai_001", "your_openai_api_key")
    # framework.add_custom_agent(openai_agent)
    
    # 添加集成Agent（使用模拟模式）
    web_agent = WebSearchIntegratedAgent("web_search_001")
    framework.add_custom_agent(web_agent)
    
    db_config = {"type": "postgresql", "host": "localhost", "port": 5432}
    db_agent = DatabaseIntegratedAgent("db_001", db_config)
    framework.add_custom_agent(db_agent)
    
    api_configs = {
        "news_api": {"key": "demo_key", "endpoint": "https://newsapi.org/v2"},
        "academic_api": {"key": "demo_key", "endpoint": "https://api.crossref.org"},
        "market_data_api": {"key": "demo_key", "endpoint": "https://api.marketdata.com"}
    }
    api_agent = APIAggregatorAgent("api_aggregator_001", api_configs)
    framework.add_custom_agent(api_agent)
    
    # 创建监控Agent
    monitor_agent = RealTimeMonitoringAgent("monitor_001")
    framework.add_custom_agent(monitor_agent)
    
    print(f"🤖 集成完成，共注册 {len(framework.coordinator.agents)} 个Agent")
    print("   包含: 基础Agent + 网络搜索 + 数据库查询 + API聚合 + 实时监控")
    print()
    
    # 执行集成研究任务
    research_objective = "分析区块链技术在金融服务领域的应用现状、技术挑战和发展前景"
    
    print(f"🎯 集成研究任务: {research_objective}")
    print()
    
    # 开始监控
    monitoring_task = asyncio.create_task(
        periodic_monitoring(monitor_agent, framework, interval=5)
    )
    
    try:
        # 执行研究
        result = await framework.conduct_research(research_objective)
        
        print("✅ 集成研究完成!")
        print(f"   计划执行: {result['plan'].id}")
        print(f"   成功率: {result['execution_report']['success_rate']:.1%}")
        print(f"   参与Agent: {len(result['agents_used'])} 个")
        
        # 显示监控数据
        monitoring_task.cancel()
        
        final_monitoring = await monitor_agent.monitor_research_progress(framework)
        print(f"\n📊 最终监控报告:")
        print(f"   系统健康状态: {final_monitoring['system_health']}")
        print(f"   告警数量: {len(final_monitoring['alerts'])}")
        if final_monitoring['alerts']:
            for alert in final_monitoring['alerts']:
                print(f"   ⚠️  {alert}")
        
    except Exception as e:
        monitoring_task.cancel()
        print(f"❌ 集成研究失败: {e}")

async def periodic_monitoring(monitor_agent, framework, interval: int = 10):
    """周期性监控"""
    try:
        while True:
            await asyncio.sleep(interval)
            monitoring_result = await monitor_agent.monitor_research_progress(framework)
            
            if monitoring_result["alerts"]:
                print(f"⚠️  监控告警: {len(monitoring_result['alerts'])} 个问题")
                for alert in monitoring_result["alerts"]:
                    print(f"   - {alert}")
    except asyncio.CancelledError:
        print("📊 监控已停止")

class ResearchPipeline:
    """研究流水线 - 管理端到端的研究流程"""
    
    def __init__(self, framework: HybridResearchFramework):
        self.framework = framework
        self.pipeline_stages = [
            "数据收集",
            "初步分析", 
            "深度研究",
            "结果验证",
            "报告生成"
        ]
    
    async def run_pipeline(self, research_topic: str) -> Dict[str, Any]:
        """运行完整的研究流水线"""
        pipeline_results = []
        
        for stage in self.pipeline_stages:
            stage_objective = f"{stage}: {research_topic}"
            
            print(f"🔄 流水线阶段: {stage}")
            stage_result = await self.framework.conduct_research(stage_objective)
            
            pipeline_results.append({
                "stage": stage,
                "result": stage_result,
                "success": stage_result["execution_report"]["success_rate"] > 0.7
            })
            
            print(f"   {'✅' if pipeline_results[-1]['success'] else '❌'} {stage} 完成")
        
        return {
            "pipeline_topic": research_topic,
            "stages_completed": len([r for r in pipeline_results if r["success"]]),
            "total_stages": len(self.pipeline_stages),
            "pipeline_success": all(r["success"] for r in pipeline_results),
            "detailed_results": pipeline_results
        }

async def pipeline_demo():
    """流水线演示"""
    print("🏭 研究流水线演示")
    print("=" * 40)
    
    framework = HybridResearchFramework()
    pipeline = ResearchPipeline(framework)
    
    research_topic = "元宇宙技术的发展现状和商业应用前景"
    
    print(f"🎯 流水线研究主题: {research_topic}")
    print(f"📋 流水线阶段: {' → '.join(pipeline.pipeline_stages)}")
    print()
    
    result = await pipeline.run_pipeline(research_topic)
    
    print(f"\n🏁 流水线执行完成!")
    print(f"   完成阶段: {result['stages_completed']}/{result['total_stages']}")
    print(f"   整体成功: {'✅' if result['pipeline_success'] else '❌'}")

if __name__ == "__main__":
    async def main():
        print("🌐 混合深度研究框架 - 集成演示")
        print("=" * 60)
        
        # 集成演示
        await integration_demo()
        
        print("\n" + "=" * 60)
        
        # 流水线演示
        await pipeline_demo()
        
        print("\n🎊 集成演示完成!")
    
    asyncio.run(main())