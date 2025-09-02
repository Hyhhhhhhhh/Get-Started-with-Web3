# 混合深度研究框架使用指南

## 🚀 快速开始

### 1. 环境准备
```bash
# 克隆或下载框架代码
# 安装依赖
pip install -r requirements.txt

# 验证安装
python3 verify_framework.py
```

### 2. 基础使用

```python
import asyncio
from hybrid_research_framework import HybridResearchFramework

async def basic_research():
    # 创建框架实例
    framework = HybridResearchFramework()
    
    # 执行研究任务
    result = await framework.conduct_research(
        "分析人工智能在教育领域的应用现状和发展趋势"
    )
    
    # 查看结果
    print(f"研究完成，成功率: {result['execution_report']['success_rate']:.1%}")
    return result

# 运行
result = asyncio.run(basic_research())
```

## 🎯 核心概念

### Plan-Execution (宏观规划)
- **目标**: 整体任务规划和策略制定
- **特点**: 结构化、可预测、资源优化
- **实现**: `PlannerAgent` 负责任务分解和依赖管理

### ReAct-Agent (微观执行)  
- **目标**: 灵活的推理-行动循环
- **特点**: 动态适应、实时调整、可解释
- **实现**: `ReactExecutorAgent` 执行 Thought→Action→Observation 循环

### 多Agent协作
- **目标**: 专业化分工和并行处理
- **特点**: 能力互补、负载均衡、容错处理
- **实现**: `MultiAgentCoordinator` 管理Agent协作

## 🛠️ 高级功能

### 1. 自定义Agent

```python
from hybrid_research_framework import ReactExecutorAgent

class MySpecializedAgent(ReactExecutorAgent):
    def __init__(self, agent_id: str):
        super().__init__(agent_id, ["specialized_capability"])
    
    async def _search_information(self, task):
        # 实现专门的搜索逻辑
        return {"specialized_result": "定制搜索结果"}

# 注册到框架
framework = HybridResearchFramework()
specialized_agent = MySpecializedAgent("specialist_001")
framework.add_custom_agent(specialized_agent)
```

### 2. 集成外部API

```python
from integration_examples import OpenAIIntegratedAgent, WebSearchIntegratedAgent

# 集成OpenAI (需要API密钥)
openai_agent = OpenAIIntegratedAgent("openai_001", "your_api_key")
framework.add_custom_agent(openai_agent)

# 集成网络搜索
search_agent = WebSearchIntegratedAgent("search_001", "search_api_key")
framework.add_custom_agent(search_agent)
```

### 3. 结构化研究

```python
from advanced_example import ResearchOrchestrator

orchestrator = ResearchOrchestrator(framework)

# 使用预定义模板
report = await orchestrator.conduct_structured_research(
    "technology_analysis",  # 研究类型
    "量子计算技术发展分析"  # 研究目标
)
```

### 4. 并行研究

```python
# 同时执行多个研究任务
research_tasks = [
    "AI在医疗领域的应用",
    "区块链技术发展趋势", 
    "可再生能源技术分析"
]

# 并行执行
results = await asyncio.gather(*[
    framework.conduct_research(task) for task in research_tasks
])
```

## 📊 监控和调试

### 1. 实时监控

```python
from integration_examples import RealTimeMonitoringAgent

monitor = RealTimeMonitoringAgent("monitor_001")
framework.add_custom_agent(monitor)

# 获取监控报告
monitoring_report = await monitor.monitor_research_progress(framework)
print(f"系统状态: {monitoring_report['system_health']}")
```

### 2. 性能分析

```python
# 获取框架状态
status = framework.get_framework_status()

# 分析Agent性能
for agent_id, details in status['agent_details'].items():
    metrics = details['performance']
    print(f"{agent_id}: 完成{metrics['tasks_completed']}个任务")
```

### 3. 调试信息

```python
# 查看推理历史
for agent in framework.coordinator.agents.values():
    if hasattr(agent, 'reasoning_history'):
        print(f"Agent {agent.agent_id} 推理历史:")
        for step in agent.reasoning_history:
            print(f"  {step['iteration']}: {step['thought']}")
```

## 🔧 配置选项

### 1. 使用配置文件

```python
from config import get_default_config, RESEARCH_TEMPLATES

# 加载配置
config = get_default_config()
config.max_parallel_tasks = 5
config.log_level = "DEBUG"

# 使用研究模板
template = RESEARCH_TEMPLATES["技术分析"]
print(f"模板阶段: {template['phases']}")
```

### 2. 环境变量配置

```bash
# 设置API密钥
export OPENAI_API_KEY="your_openai_key"
export SEARCH_API_KEY="your_search_key"

# 设置框架参数
export HDRF_MAX_PARALLEL_TASKS=5
export HDRF_LOG_LEVEL=INFO
```

## 📝 最佳实践

### 1. 任务设计
- **明确目标**: 确保研究目标清晰具体
- **合理分解**: 将复杂任务分解为可管理的子任务
- **设置依赖**: 正确设置任务间的依赖关系

### 2. Agent选择
- **能力匹配**: 根据任务需求选择合适的Agent
- **负载均衡**: 避免单个Agent过载
- **专业化**: 为特定领域创建专门的Agent

### 3. 性能优化
- **并行执行**: 充分利用并行处理能力
- **缓存机制**: 启用缓存减少重复计算
- **资源监控**: 定期检查系统资源使用情况

### 4. 错误处理
- **超时设置**: 为长时间运行的任务设置合理超时
- **重试机制**: 实现自动重试和降级策略
- **日志记录**: 详细记录执行过程便于调试

## 🎮 交互式使用

### 运行交互式演示
```bash
python3 run_demo.py
```

选择不同的演示模式：
- **基础演示**: 了解核心工作流程
- **高级演示**: 体验LLM集成和复杂推理
- **领域研究**: 查看专业化Agent协作
- **并行处理**: 观察多任务并行执行
- **交互模式**: 输入自定义研究目标
- **性能测试**: 评估框架性能表现

## 🔍 故障排除

### 常见问题

1. **导入错误**
   ```bash
   # 检查Python版本 (需要3.7+)
   python3 --version
   
   # 验证模块导入
   python3 verify_framework.py
   ```

2. **任务执行超时**
   ```python
   # 调整超时设置
   config.agent_timeout = 120  # 增加到120秒
   ```

3. **Agent性能问题**
   ```python
   # 检查Agent状态
   status = framework.get_framework_status()
   for agent_id, details in status['agent_details'].items():
       if details['performance']['success_rate'] < 0.8:
           print(f"Agent {agent_id} 性能不佳")
   ```

4. **内存使用过高**
   ```python
   # 限制并行任务数
   config.max_parallel_tasks = 2
   
   # 启用缓存清理
   config.cache_ttl = 1800  # 30分钟
   ```

## 📈 扩展开发

### 1. 创建新的Agent类型

```python
class NewAgentType(ReactExecutorAgent):
    def __init__(self, agent_id: str):
        super().__init__(agent_id, ["new_capability"])
    
    async def _specialized_method(self, data):
        # 实现专门的处理逻辑
        pass
```

### 2. 添加新的研究模板

```python
# 在config.py中添加新模板
RESEARCH_TEMPLATES["新研究类型"] = {
    "phases": ["阶段1", "阶段2", "阶段3"],
    "required_capabilities": ["能力1", "能力2"],
    "estimated_duration": 30
}
```

### 3. 集成新的外部服务

```python
class NewServiceAgent(ReactExecutorAgent):
    async def _call_external_service(self, params):
        # 集成新的外部API或服务
        pass
```

## 📞 支持和贡献

- **文档**: 查看 `README.md` 了解更多信息
- **示例**: 运行 `advanced_example.py` 查看高级用法
- **集成**: 参考 `integration_examples.py` 了解外部服务集成
- **配置**: 查看 `config.py` 了解配置选项

## 🔮 未来发展

框架正在持续发展，计划加入：
- 更多预训练模型集成
- 图形化界面和可视化
- 分布式计算支持
- 更丰富的专业领域Agent
- 实时协作和共享功能