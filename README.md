# 混合深度研究框架 (Hybrid Deep Research Framework)

一个结合Plan-Execution宏观规划和ReAct-Agent微观执行优势的智能研究框架，支持多Agent协作进行复杂研究任务。

## 🌟 核心特性

### 1. 混合方法论
- **宏观层面**: 使用Plan-Execution进行整体规划和任务分解
- **微观层面**: 采用ReAct-Agent的灵活推理和动态执行
- **协作机制**: 多Agent协同工作，各司其职

### 2. 智能Agent系统
- **PlannerAgent**: 负责任务规划和策略制定
- **ReactExecutorAgent**: 执行具体任务，支持推理-行动循环
- **专业化Agent**: 支持领域特定的研究能力
- **协调器**: 管理Agent间的协作和任务分配

### 3. 灵活的任务管理
- 任务依赖关系处理
- 动态优先级调整
- 实时状态监控
- 错误恢复机制

## 🏗️ 架构设计

```
┌─────────────────────────────────────────────────────────────┐
│                  HybridResearchFramework                    │
├─────────────────────────────────────────────────────────────┤
│  MultiAgentCoordinator                                      │
│  ├─ PlannerAgent (宏观规划)                                  │
│  │  └─ Plan-Execution 方法论                               │
│  ├─ ReactExecutorAgent (微观执行)                           │
│  │  └─ ReAct 推理-行动循环                                  │
│  ├─ 专业化Agent                                             │
│  │  ├─ WebSearchAgent                                       │
│  │  ├─ DataAnalysisAgent                                    │
│  │  ├─ ExpertConsultationAgent                             │
│  │  └─ LLMIntegratedAgent                                   │
│  └─ 任务调度和协调机制                                       │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 快速开始

### 安装依赖
```bash
pip install -r requirements.txt
```

### 基础使用

```python
import asyncio
from hybrid_research_framework import HybridResearchFramework

async def main():
    # 创建框架实例
    framework = HybridResearchFramework()
    
    # 执行研究任务
    result = await framework.conduct_research(
        "分析2024年人工智能在医疗领域的最新应用"
    )
    
    print(f"研究完成，成功率: {result['execution_report']['success_rate']:.1%}")

asyncio.run(main())
```

### 高级使用

```python
from advanced_example import ResearchOrchestrator, LLMIntegratedAgent

async def advanced_usage():
    framework = HybridResearchFramework()
    
    # 添加专业Agent
    llm_agent = LLMIntegratedAgent("llm_001", "gpt-4")
    framework.add_custom_agent(llm_agent)
    
    # 使用研究编排器
    orchestrator = ResearchOrchestrator(framework)
    
    # 执行结构化研究
    report = await orchestrator.conduct_structured_research(
        "technology_analysis",
        "量子计算技术发展趋势"
    )
    
    return report
```

## 📋 工作流程

### 1. Plan-Execution (宏观规划)
```
用户输入 → PlannerAgent分析 → 生成执行计划 → 任务分解 → 依赖关系建立
```

### 2. ReAct-Agent (微观执行)
```
任务接收 → 推理分析 → 执行行动 → 观察结果 → 调整策略 → 循环迭代
```

### 3. 多Agent协作
```
任务分配 → Agent并行执行 → 结果汇总 → 协调优化 → 最终输出
```

## 🎯 使用场景

### 学术研究
- 文献综述和理论分析
- 实证研究和数据分析
- 跨学科研究协作

### 商业分析
- 市场研究和竞争分析
- 技术趋势预测
- 商业模式评估

### 技术调研
- 技术方案比较
- 最佳实践研究
- 创新技术评估

## 🔧 自定义扩展

### 创建自定义Agent

```python
class MyCustomAgent(ReactExecutorAgent):
    def __init__(self, agent_id: str):
        super().__init__(agent_id, ["custom_capability"])
    
    async def _search_information(self, task: Task) -> Dict[str, Any]:
        # 实现自定义搜索逻辑
        return {"custom_result": "专业搜索结果"}

# 注册到框架
framework = HybridResearchFramework()
custom_agent = MyCustomAgent("custom_001")
framework.add_custom_agent(custom_agent)
```

### 集成外部API

```python
class APIIntegratedAgent(ReactExecutorAgent):
    def __init__(self, agent_id: str, api_config: Dict):
        super().__init__(agent_id, ["api_integration"])
        self.api_config = api_config
    
    async def _search_information(self, task: Task) -> Dict[str, Any]:
        # 集成真实的搜索API
        # response = await call_external_api(task.description)
        # return process_api_response(response)
        pass
```

## 📊 性能监控

框架提供详细的性能监控和分析：

- **任务执行统计**: 完成率、执行时间、错误率
- **Agent性能分析**: 各Agent的工作效率和专业度
- **协作效果评估**: Agent间协作的效果和优化建议
- **资源使用情况**: 计算资源和时间的使用分析

## 🔄 扩展方向

### 1. 集成真实LLM
- OpenAI GPT系列
- Anthropic Claude
- 开源模型（LLaMA、ChatGLM等）

### 2. 外部工具集成
- 搜索引擎API
- 学术数据库
- 专业工具和服务

### 3. 高级协作模式
- 层次化Agent组织
- 动态团队组建
- 跨领域知识融合

## 📝 许可证

MIT License

## 🤝 贡献

欢迎提交Issue和Pull Request来改进这个框架！

## 📞 联系方式

如有问题或建议，请通过GitHub Issues联系我们。