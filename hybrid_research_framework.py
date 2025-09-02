"""
混合深度研究框架 (Hybrid Deep Research Framework)
结合Plan-Execution宏观规划和ReAct-Agent微观执行的优势
支持多Agent协作进行复杂研究任务
"""

import asyncio
import json
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import List, Dict, Any, Optional, Callable
from datetime import datetime
import logging

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress" 
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

class AgentType(Enum):
    PLANNER = "planner"
    EXECUTOR = "executor"
    RESEARCHER = "researcher"
    ANALYZER = "analyzer"
    COORDINATOR = "coordinator"

@dataclass
class Task:
    """任务数据结构"""
    id: str
    description: str
    priority: int = 1
    status: TaskStatus = TaskStatus.PENDING
    dependencies: List[str] = field(default_factory=list)
    assigned_agent: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.now)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    result: Any = None
    error: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Plan:
    """执行计划数据结构"""
    id: str
    objective: str
    tasks: List[Task]
    created_at: datetime = field(default_factory=datetime.now)
    estimated_duration: Optional[int] = None  # 预估执行时间（分钟）
    actual_duration: Optional[int] = None
    success_criteria: List[str] = field(default_factory=list)
    
    def get_ready_tasks(self) -> List[Task]:
        """获取可以执行的任务（依赖已完成）"""
        completed_task_ids = {task.id for task in self.tasks if task.status == TaskStatus.COMPLETED}
        ready_tasks = []
        
        for task in self.tasks:
            if task.status == TaskStatus.PENDING:
                if all(dep_id in completed_task_ids for dep_id in task.dependencies):
                    ready_tasks.append(task)
        
        return sorted(ready_tasks, key=lambda t: t.priority, reverse=True)

class BaseAgent(ABC):
    """Agent基础抽象类"""
    
    def __init__(self, agent_id: str, agent_type: AgentType, capabilities: List[str]):
        self.agent_id = agent_id
        self.agent_type = agent_type
        self.capabilities = capabilities
        self.is_busy = False
        self.current_task: Optional[Task] = None
        self.performance_metrics = {
            "tasks_completed": 0,
            "success_rate": 0.0,
            "avg_execution_time": 0.0
        }
    
    @abstractmethod
    async def execute_task(self, task: Task) -> Any:
        """执行具体任务"""
        pass
    
    def can_handle_task(self, task: Task) -> bool:
        """判断是否能处理该任务"""
        return not self.is_busy and any(cap in task.description.lower() for cap in self.capabilities)

class PlannerAgent(BaseAgent):
    """规划Agent - 负责宏观层面的Plan-Execution"""
    
    def __init__(self, agent_id: str = "planner_001"):
        super().__init__(agent_id, AgentType.PLANNER, ["planning", "decomposition", "strategy"])
    
    async def execute_task(self, task: Task) -> Plan:
        """执行规划任务，生成详细计划"""
        self.is_busy = True
        self.current_task = task
        
        try:
            logger.info(f"PlannerAgent {self.agent_id} 开始规划任务: {task.description}")
            
            # 模拟规划过程
            await asyncio.sleep(1)
            
            # 基于任务描述生成子任务
            plan = await self._generate_plan(task.description)
            
            task.status = TaskStatus.COMPLETED
            task.result = plan
            task.completed_at = datetime.now()
            
            logger.info(f"规划完成，生成了 {len(plan.tasks)} 个子任务")
            return plan
            
        except Exception as e:
            task.status = TaskStatus.FAILED
            task.error = str(e)
            logger.error(f"规划失败: {e}")
            raise
        finally:
            self.is_busy = False
            self.current_task = None
    
    async def _generate_plan(self, objective: str) -> Plan:
        """生成执行计划"""
        # 这里可以集成LLM来生成更智能的计划
        # 目前使用规则化的方式演示
        
        plan_id = f"plan_{int(time.time())}"
        tasks = []
        
        # 根据目标类型生成不同的任务计划
        if "研究" in objective or "分析" in objective:
            tasks = [
                Task("task_1", "信息收集：搜集相关资料和数据", priority=3, 
                     metadata={"type": "research", "tools": ["search", "database"]}),
                Task("task_2", "数据分析：处理和分析收集的信息", priority=2, 
                     dependencies=["task_1"], metadata={"type": "analysis"}),
                Task("task_3", "深度分析：进行专业领域的深入研究", priority=2,
                     dependencies=["task_2"], metadata={"type": "deep_analysis"}),
                Task("task_4", "结果整合：汇总分析结果并生成报告", priority=1,
                     dependencies=["task_3"], metadata={"type": "integration"})
            ]
        elif "开发" in objective or "实现" in objective:
            tasks = [
                Task("task_1", "需求分析：明确功能需求和技术方案", priority=3,
                     metadata={"type": "analysis"}),
                Task("task_2", "架构设计：设计系统架构和模块划分", priority=2,
                     dependencies=["task_1"], metadata={"type": "design"}),
                Task("task_3", "核心实现：开发核心功能模块", priority=2,
                     dependencies=["task_2"], metadata={"type": "implementation"}),
                Task("task_4", "测试验证：测试功能并优化性能", priority=1,
                     dependencies=["task_3"], metadata={"type": "testing"})
            ]
        else:
            # 通用任务分解
            tasks = [
                Task("task_1", f"准备阶段：分析和准备 - {objective}", priority=2),
                Task("task_2", f"执行阶段：主要工作执行 - {objective}", priority=3, dependencies=["task_1"]),
                Task("task_3", f"完善阶段：结果整理和优化 - {objective}", priority=1, dependencies=["task_2"])
            ]
        
        return Plan(
            id=plan_id,
            objective=objective,
            tasks=tasks,
            estimated_duration=len(tasks) * 10,  # 每个任务预估10分钟
            success_criteria=[
                "所有子任务成功完成",
                "结果质量符合预期",
                "在预估时间内完成"
            ]
        )

class ReactExecutorAgent(BaseAgent):
    """ReAct执行Agent - 负责微观层面的灵活推理和执行"""
    
    def __init__(self, agent_id: str, specialized_capabilities: List[str]):
        base_capabilities = ["reasoning", "acting", "observation", "adaptation"]
        all_capabilities = base_capabilities + specialized_capabilities
        super().__init__(agent_id, AgentType.EXECUTOR, all_capabilities)
        self.reasoning_history: List[Dict[str, Any]] = []
    
    async def execute_task(self, task: Task) -> Any:
        """使用ReAct模式执行任务"""
        self.is_busy = True
        self.current_task = task
        
        try:
            logger.info(f"ReactExecutorAgent {self.agent_id} 开始执行任务: {task.description}")
            
            task.status = TaskStatus.IN_PROGRESS
            task.started_at = datetime.now()
            
            # ReAct循环：推理 -> 行动 -> 观察
            result = await self._react_loop(task)
            
            task.status = TaskStatus.COMPLETED
            task.result = result
            task.completed_at = datetime.now()
            
            self.performance_metrics["tasks_completed"] += 1
            
            logger.info(f"任务执行完成: {task.id}")
            return result
            
        except Exception as e:
            task.status = TaskStatus.FAILED
            task.error = str(e)
            logger.error(f"任务执行失败: {e}")
            raise
        finally:
            self.is_busy = False
            self.current_task = None
    
    async def _react_loop(self, task: Task) -> Any:
        """ReAct推理-行动循环"""
        max_iterations = 5
        iteration = 0
        context = {"task": task, "observations": []}
        
        while iteration < max_iterations:
            iteration += 1
            logger.info(f"ReAct循环 - 第{iteration}轮")
            
            # 1. 推理阶段 (Reasoning)
            thought = await self._reasoning_phase(context)
            
            # 2. 行动阶段 (Acting)
            action_result = await self._acting_phase(thought, context)
            
            # 3. 观察阶段 (Observation)
            observation = await self._observation_phase(action_result, context)
            
            # 记录推理历史
            self.reasoning_history.append({
                "iteration": iteration,
                "thought": thought,
                "action": action_result,
                "observation": observation,
                "timestamp": datetime.now().isoformat()
            })
            
            # 检查是否完成任务
            if observation.get("task_completed", False):
                return observation.get("final_result", action_result)
            
            # 更新上下文
            context["observations"].append(observation)
        
        # 如果循环结束仍未完成，返回当前最佳结果
        return self._synthesize_final_result(context)
    
    async def _reasoning_phase(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """推理阶段：分析当前状态，制定下一步行动"""
        await asyncio.sleep(0.5)  # 模拟推理时间
        
        task = context["task"]
        observations = context["observations"]
        
        # 模拟推理过程
        thought = {
            "analysis": f"正在分析任务: {task.description}",
            "current_progress": len(observations),
            "next_action": self._determine_next_action(task, observations),
            "reasoning": "基于当前信息和任务要求，确定最佳行动方案"
        }
        
        logger.info(f"推理结果: {thought['next_action']}")
        return thought
    
    async def _acting_phase(self, thought: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """行动阶段：执行具体操作"""
        await asyncio.sleep(1)  # 模拟行动执行时间
        
        action = thought["next_action"]
        
        # 根据行动类型执行不同操作
        if action == "search_information":
            result = await self._search_information(context["task"])
        elif action == "analyze_data":
            result = await self._analyze_data(context)
        elif action == "synthesize_results":
            result = await self._synthesize_results(context)
        else:
            result = {"action": action, "result": "模拟执行结果", "timestamp": datetime.now().isoformat()}
        
        logger.info(f"行动执行完成: {action}")
        return result
    
    async def _observation_phase(self, action_result: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """观察阶段：分析行动结果，判断任务状态"""
        await asyncio.sleep(0.3)  # 模拟观察分析时间
        
        observation = {
            "action_success": True,
            "result_quality": "good",
            "new_information": action_result,
            "task_progress": (len(context["observations"]) + 1) / 4,  # 假设4步完成
            "task_completed": False,
            "next_steps": []
        }
        
        # 判断任务是否完成
        if observation["task_progress"] >= 1.0:
            observation["task_completed"] = True
            observation["final_result"] = self._synthesize_final_result(context)
        
        logger.info(f"观察结果: 进度 {observation['task_progress']:.1%}")
        return observation
    
    def _determine_next_action(self, task: Task, observations: List[Dict]) -> str:
        """根据任务状态确定下一步行动"""
        progress = len(observations)
        
        if progress == 0:
            return "search_information"
        elif progress == 1:
            return "analyze_data"
        elif progress == 2:
            return "synthesize_results"
        else:
            return "finalize_task"
    
    async def _search_information(self, task: Task) -> Dict[str, Any]:
        """搜索信息"""
        return {
            "action": "search_information",
            "query": task.description,
            "results": [
                {"source": "学术论文", "content": "相关研究内容1", "relevance": 0.9},
                {"source": "技术文档", "content": "相关技术内容2", "relevance": 0.8},
                {"source": "行业报告", "content": "相关行业内容3", "relevance": 0.7}
            ],
            "timestamp": datetime.now().isoformat()
        }
    
    async def _analyze_data(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """分析数据"""
        return {
            "action": "analyze_data",
            "analysis": {
                "key_findings": ["发现1", "发现2", "发现3"],
                "patterns": ["模式1", "模式2"],
                "insights": ["洞察1", "洞察2"]
            },
            "confidence": 0.85,
            "timestamp": datetime.now().isoformat()
        }
    
    async def _synthesize_results(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """综合结果"""
        return {
            "action": "synthesize_results",
            "synthesis": {
                "summary": "综合分析结果摘要",
                "conclusions": ["结论1", "结论2", "结论3"],
                "recommendations": ["建议1", "建议2"]
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def _synthesize_final_result(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """综合最终结果"""
        return {
            "task_id": context["task"].id,
            "final_result": "任务执行完成",
            "reasoning_history": self.reasoning_history,
            "summary": "基于ReAct循环完成的任务结果",
            "timestamp": datetime.now().isoformat()
        }

class MultiAgentCoordinator:
    """多Agent协调器"""
    
    def __init__(self):
        self.agents: Dict[str, BaseAgent] = {}
        self.active_plans: Dict[str, Plan] = {}
        self.task_queue: List[Task] = []
        self.coordination_history: List[Dict[str, Any]] = []
    
    def register_agent(self, agent: BaseAgent):
        """注册Agent"""
        self.agents[agent.agent_id] = agent
        logger.info(f"注册Agent: {agent.agent_id} ({agent.agent_type.value})")
    
    def assign_task_to_agent(self, task: Task) -> Optional[BaseAgent]:
        """为任务分配最适合的Agent"""
        available_agents = [agent for agent in self.agents.values() if agent.can_handle_task(task)]
        
        if not available_agents:
            return None
        
        # 选择最适合的Agent（这里简化为选择第一个可用的）
        selected_agent = available_agents[0]
        task.assigned_agent = selected_agent.agent_id
        
        logger.info(f"任务 {task.id} 分配给 Agent {selected_agent.agent_id}")
        return selected_agent
    
    async def execute_plan(self, plan: Plan) -> Dict[str, Any]:
        """执行整个计划"""
        logger.info(f"开始执行计划: {plan.objective}")
        self.active_plans[plan.id] = plan
        
        start_time = datetime.now()
        completed_tasks = []
        failed_tasks = []
        
        while True:
            # 获取可执行的任务
            ready_tasks = plan.get_ready_tasks()
            
            if not ready_tasks:
                # 检查是否所有任务都已完成
                remaining_tasks = [t for t in plan.tasks if t.status not in [TaskStatus.COMPLETED, TaskStatus.FAILED]]
                if not remaining_tasks:
                    break
                else:
                    # 等待正在执行的任务完成
                    await asyncio.sleep(1)
                    continue
            
            # 并行执行多个任务
            execution_tasks = []
            for task in ready_tasks[:3]:  # 限制并行数量
                agent = self.assign_task_to_agent(task)
                if agent:
                    execution_tasks.append(self._execute_single_task(agent, task))
            
            if execution_tasks:
                results = await asyncio.gather(*execution_tasks, return_exceptions=True)
                
                for i, result in enumerate(results):
                    task = ready_tasks[i]
                    if isinstance(result, Exception):
                        failed_tasks.append(task)
                        logger.error(f"任务执行失败: {task.id} - {result}")
                    else:
                        completed_tasks.append(task)
                        logger.info(f"任务执行成功: {task.id}")
        
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds() / 60
        plan.actual_duration = duration
        
        # 生成执行报告
        execution_report = {
            "plan_id": plan.id,
            "objective": plan.objective,
            "total_tasks": len(plan.tasks),
            "completed_tasks": len(completed_tasks),
            "failed_tasks": len(failed_tasks),
            "success_rate": len(completed_tasks) / len(plan.tasks) if plan.tasks else 0,
            "duration_minutes": duration,
            "detailed_results": [task.result for task in completed_tasks if task.result]
        }
        
        logger.info(f"计划执行完成: {plan.id}, 成功率: {execution_report['success_rate']:.1%}")
        return execution_report
    
    async def _execute_single_task(self, agent: BaseAgent, task: Task) -> Any:
        """执行单个任务"""
        try:
            result = await agent.execute_task(task)
            
            # 记录协调历史
            self.coordination_history.append({
                "timestamp": datetime.now().isoformat(),
                "action": "task_completed",
                "agent_id": agent.agent_id,
                "task_id": task.id,
                "success": True
            })
            
            return result
        except Exception as e:
            self.coordination_history.append({
                "timestamp": datetime.now().isoformat(),
                "action": "task_failed",
                "agent_id": agent.agent_id,
                "task_id": task.id,
                "error": str(e),
                "success": False
            })
            raise

class HybridResearchFramework:
    """混合深度研究框架主类"""
    
    def __init__(self):
        self.coordinator = MultiAgentCoordinator()
        self.research_history: List[Dict[str, Any]] = []
        self._setup_default_agents()
    
    def _setup_default_agents(self):
        """设置默认的Agent团队"""
        # 规划Agent
        planner = PlannerAgent("planner_001")
        self.coordinator.register_agent(planner)
        
        # 专业研究Agent
        research_agent = ReactExecutorAgent("researcher_001", ["research", "information_gathering", "web_search"])
        self.coordinator.register_agent(research_agent)
        
        # 数据分析Agent
        analysis_agent = ReactExecutorAgent("analyzer_001", ["analysis", "data_processing", "pattern_recognition"])
        self.coordinator.register_agent(analysis_agent)
        
        # 综合Agent
        synthesis_agent = ReactExecutorAgent("synthesizer_001", ["integration", "report_generation", "summarization"])
        self.coordinator.register_agent(synthesis_agent)
    
    async def conduct_research(self, research_objective: str) -> Dict[str, Any]:
        """执行深度研究任务"""
        logger.info(f"开始深度研究: {research_objective}")
        
        # 第一阶段：使用PlannerAgent进行宏观规划
        planning_task = Task(
            id=f"planning_{int(time.time())}",
            description=f"为以下研究目标制定详细计划: {research_objective}",
            priority=3
        )
        
        planner = self.coordinator.agents["planner_001"]
        plan = await planner.execute_task(planning_task)
        
        # 第二阶段：使用ReactExecutorAgent执行具体任务
        execution_report = await self.coordinator.execute_plan(plan)
        
        # 记录研究历史
        research_record = {
            "objective": research_objective,
            "plan": plan,
            "execution_report": execution_report,
            "timestamp": datetime.now().isoformat(),
            "agents_used": list(self.coordinator.agents.keys())
        }
        self.research_history.append(research_record)
        
        return research_record
    
    def get_framework_status(self) -> Dict[str, Any]:
        """获取框架状态"""
        return {
            "registered_agents": len(self.coordinator.agents),
            "active_plans": len(self.coordinator.active_plans),
            "completed_research": len(self.research_history),
            "agent_details": {
                agent_id: {
                    "type": agent.agent_type.value,
                    "capabilities": agent.capabilities,
                    "is_busy": agent.is_busy,
                    "performance": agent.performance_metrics
                }
                for agent_id, agent in self.coordinator.agents.items()
            }
        }
    
    def add_custom_agent(self, agent: BaseAgent):
        """添加自定义Agent"""
        self.coordinator.register_agent(agent)

# 专业化的Agent实现示例
class WebSearchAgent(ReactExecutorAgent):
    """专门用于网络搜索的Agent"""
    
    def __init__(self, agent_id: str = "web_searcher_001"):
        super().__init__(agent_id, ["web_search", "information_extraction", "source_verification"])
    
    async def _search_information(self, task: Task) -> Dict[str, Any]:
        """增强的网络搜索功能"""
        # 这里可以集成真实的搜索API
        return {
            "action": "web_search",
            "query": task.description,
            "results": [
                {
                    "title": "相关研究论文",
                    "url": "https://example.com/paper1",
                    "snippet": "详细的研究内容摘要...",
                    "relevance_score": 0.95
                },
                {
                    "title": "行业报告",
                    "url": "https://example.com/report1", 
                    "snippet": "行业发展趋势分析...",
                    "relevance_score": 0.88
                }
            ],
            "search_metadata": {
                "total_results": 156,
                "search_time": 0.8,
                "sources_verified": True
            }
        }

class DataAnalysisAgent(ReactExecutorAgent):
    """专门用于数据分析的Agent"""
    
    def __init__(self, agent_id: str = "data_analyst_001"):
        super().__init__(agent_id, ["data_analysis", "statistical_analysis", "visualization"])
    
    async def _analyze_data(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """增强的数据分析功能"""
        observations = context["observations"]
        
        # 模拟数据分析过程
        analysis_result = {
            "action": "data_analysis",
            "statistical_summary": {
                "data_points": len(observations) * 10,
                "key_metrics": {
                    "accuracy": 0.92,
                    "completeness": 0.88,
                    "reliability": 0.85
                }
            },
            "patterns_identified": [
                "趋势模式1：数据呈现上升趋势",
                "关联模式2：变量间存在强相关性",
                "异常模式3：发现3个异常数据点"
            ],
            "insights": [
                "洞察1：主要影响因素分析",
                "洞察2：未来发展预测",
                "洞察3：风险评估结果"
            ]
        }
        
        return analysis_result

# 使用示例和测试函数
async def demo_hybrid_research():
    """演示混合研究框架的使用"""
    print("=== 混合深度研究框架演示 ===\n")
    
    # 创建框架实例
    framework = HybridResearchFramework()
    
    # 添加专业化Agent
    framework.add_custom_agent(WebSearchAgent())
    framework.add_custom_agent(DataAnalysisAgent())
    
    # 显示框架状态
    status = framework.get_framework_status()
    print(f"框架状态: {status['registered_agents']} 个Agent已注册")
    print(f"Agent详情:")
    for agent_id, details in status['agent_details'].items():
        print(f"  - {agent_id}: {details['type']} ({', '.join(details['capabilities'])})")
    print()
    
    # 执行研究任务
    research_objectives = [
        "分析2024年人工智能在医疗领域的最新应用和发展趋势",
        "研究量子计算技术的商业化进展和挑战",
        "调研可持续能源技术的创新突破和市场前景"
    ]
    
    for objective in research_objectives:
        print(f"🔍 开始研究: {objective}")
        print("-" * 60)
        
        try:
            research_result = await framework.conduct_research(objective)
            
            print(f"✅ 研究完成!")
            print(f"   计划ID: {research_result['plan'].id}")
            print(f"   任务数量: {len(research_result['plan'].tasks)}")
            print(f"   成功率: {research_result['execution_report']['success_rate']:.1%}")
            print(f"   执行时长: {research_result['execution_report']['duration_minutes']:.1f}分钟")
            print()
            
        except Exception as e:
            print(f"❌ 研究失败: {e}")
            print()
    
    # 显示最终统计
    final_status = framework.get_framework_status()
    print("=== 最终统计 ===")
    print(f"完成研究数量: {final_status['completed_research']}")
    print(f"Agent性能统计:")
    for agent_id, details in final_status['agent_details'].items():
        metrics = details['performance']
        print(f"  - {agent_id}: 完成{metrics['tasks_completed']}个任务")

if __name__ == "__main__":
    # 运行演示
    asyncio.run(demo_hybrid_research())