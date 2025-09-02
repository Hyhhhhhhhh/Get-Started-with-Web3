"""
混合深度研究框架配置文件
用于配置各种Agent和外部服务的参数
"""

from typing import Dict, Any, List
from dataclasses import dataclass

@dataclass
class FrameworkConfig:
    """框架配置类"""
    
    # 基础配置
    max_parallel_tasks: int = 3
    default_task_timeout: int = 300  # 秒
    log_level: str = "INFO"
    
    # Agent配置
    max_react_iterations: int = 5
    agent_timeout: int = 60
    
    # 性能配置
    enable_caching: bool = True
    cache_ttl: int = 3600  # 缓存生存时间（秒）
    
    # 外部服务配置
    api_configs: Dict[str, Dict[str, Any]] = None
    
    def __post_init__(self):
        if self.api_configs is None:
            self.api_configs = {
                "openai": {
                    "api_key": "",  # 需要用户提供
                    "model": "gpt-4",
                    "max_tokens": 2000,
                    "temperature": 0.7
                },
                "search": {
                    "engine": "duckduckgo",  # 免费搜索引擎
                    "max_results": 10,
                    "safe_search": True
                },
                "database": {
                    "type": "sqlite",  # 默认使用SQLite
                    "path": "./research_data.db",
                    "timeout": 30
                }
            }

# 预定义的研究模板
RESEARCH_TEMPLATES = {
    "技术分析": {
        "description": "深入分析特定技术的发展现状和趋势",
        "phases": [
            "技术背景调研",
            "当前发展状态分析",
            "技术优势和局限性评估",
            "未来发展趋势预测",
            "应用场景和商业价值分析"
        ],
        "required_capabilities": ["research", "analysis", "prediction"],
        "estimated_duration": 45,  # 分钟
        "deliverables": ["技术报告", "趋势分析图", "应用建议"]
    },
    
    "市场研究": {
        "description": "全面分析市场状况和商业机会",
        "phases": [
            "市场规模和增长率调研",
            "竞争格局和主要玩家分析",
            "用户需求和行为研究",
            "商业模式和盈利分析",
            "风险评估和投资建议"
        ],
        "required_capabilities": ["market_analysis", "competitive_intelligence", "financial_analysis"],
        "estimated_duration": 60,
        "deliverables": ["市场报告", "竞争分析", "投资建议"]
    },
    
    "学术研究": {
        "description": "系统性的学术文献研究和理论分析",
        "phases": [
            "文献检索和筛选",
            "理论框架构建",
            "方法论设计",
            "数据分析和验证",
            "结论总结和贡献评估"
        ],
        "required_capabilities": ["literature_review", "theoretical_analysis", "methodology"],
        "estimated_duration": 90,
        "deliverables": ["文献综述", "理论模型", "研究报告"]
    },
    
    "产品分析": {
        "description": "全面分析产品的功能、市场表现和用户反馈",
        "phases": [
            "产品功能和特性分析",
            "用户体验和界面评估",
            "市场表现和销售数据",
            "用户反馈和评价分析",
            "改进建议和发展方向"
        ],
        "required_capabilities": ["product_analysis", "ux_evaluation", "user_research"],
        "estimated_duration": 40,
        "deliverables": ["产品分析报告", "用户体验评估", "改进建议"]
    }
}

# Agent能力映射
AGENT_CAPABILITIES = {
    "planner": [
        "task_decomposition",
        "strategic_planning", 
        "resource_allocation",
        "timeline_management"
    ],
    
    "researcher": [
        "information_gathering",
        "web_search",
        "literature_review",
        "fact_verification"
    ],
    
    "analyzer": [
        "data_analysis",
        "pattern_recognition",
        "statistical_analysis",
        "trend_identification"
    ],
    
    "synthesizer": [
        "information_integration",
        "report_generation",
        "summary_creation",
        "insight_extraction"
    ],
    
    "specialist": [
        "domain_expertise",
        "technical_analysis",
        "professional_consultation",
        "quality_assessment"
    ]
}

# 默认提示模板
PROMPT_TEMPLATES = {
    "planning": """
作为专业的研究规划师，请为以下研究目标制定详细的执行计划：

研究目标: {objective}

请考虑以下因素：
1. 任务的复杂程度和所需资源
2. 各子任务之间的依赖关系
3. 预估的执行时间和优先级
4. 可能的风险点和应对策略

请提供：
- 详细的任务分解
- 执行顺序和依赖关系
- 时间估算和资源需求
- 成功标准和验收条件
""",
    
    "reasoning": """
当前任务: {task_description}
已有信息: {observations}
执行进度: {progress}

请分析当前状态并确定下一步行动：
1. 评估当前进展和已获得的信息
2. 识别信息缺口和需要解决的问题
3. 确定最有效的下一步行动
4. 预测行动的预期结果和可能风险

请提供具体的分析和行动建议。
""",
    
    "synthesis": """
请基于以下信息生成综合分析报告：

研究主题: {topic}
收集的信息: {collected_data}
分析结果: {analysis_results}

请提供：
1. 关键发现和洞察总结
2. 重要趋势和模式识别
3. 结论和建议
4. 后续研究方向
"""
}

# 质量评估标准
QUALITY_METRICS = {
    "completeness": {
        "description": "信息完整性",
        "weight": 0.3,
        "criteria": [
            "是否覆盖了所有关键方面",
            "是否包含足够的细节",
            "是否有遗漏的重要信息"
        ]
    },
    
    "accuracy": {
        "description": "信息准确性", 
        "weight": 0.4,
        "criteria": [
            "信息来源是否可靠",
            "数据是否准确无误",
            "是否存在事实错误"
        ]
    },
    
    "relevance": {
        "description": "内容相关性",
        "weight": 0.2,
        "criteria": [
            "内容是否与研究目标相关",
            "是否包含无关信息",
            "重点是否突出"
        ]
    },
    
    "timeliness": {
        "description": "信息时效性",
        "weight": 0.1,
        "criteria": [
            "信息是否为最新",
            "是否包含过时内容",
            "时间敏感性如何"
        ]
    }
}

def get_default_config() -> FrameworkConfig:
    """获取默认配置"""
    return FrameworkConfig()

def get_research_template(template_name: str) -> Dict[str, Any]:
    """获取研究模板"""
    return RESEARCH_TEMPLATES.get(template_name, {})

def get_agent_capabilities(agent_type: str) -> List[str]:
    """获取Agent能力列表"""
    return AGENT_CAPABILITIES.get(agent_type, [])

def get_prompt_template(template_type: str) -> str:
    """获取提示模板"""
    return PROMPT_TEMPLATES.get(template_type, "")

# 示例配置
EXAMPLE_CONFIGS = {
    "development": {
        "max_parallel_tasks": 2,
        "log_level": "DEBUG",
        "enable_caching": False
    },
    
    "production": {
        "max_parallel_tasks": 5,
        "log_level": "WARNING", 
        "enable_caching": True,
        "cache_ttl": 7200
    },
    
    "research_intensive": {
        "max_parallel_tasks": 8,
        "max_react_iterations": 10,
        "agent_timeout": 120
    }
}