#!/usr/bin/env python3
"""
最简化的框架验证脚本
"""

print("🧪 验证混合深度研究框架")
print("=" * 40)

# 1. 测试基础导入
try:
    import asyncio
    import json
    import time
    from dataclasses import dataclass
    from enum import Enum
    from typing import List, Dict, Any
    from datetime import datetime
    print("✅ 基础库导入成功")
except ImportError as e:
    print(f"❌ 基础库导入失败: {e}")
    exit(1)

# 2. 测试框架导入
try:
    from hybrid_research_framework import HybridResearchFramework, TaskStatus, AgentType
    print("✅ 框架模块导入成功")
except ImportError as e:
    print(f"❌ 框架模块导入失败: {e}")
    exit(1)

# 3. 测试框架创建
try:
    framework = HybridResearchFramework()
    print("✅ 框架实例创建成功")
except Exception as e:
    print(f"❌ 框架创建失败: {e}")
    exit(1)

# 4. 测试状态检查
try:
    status = framework.get_framework_status()
    print(f"✅ 状态检查成功，注册了 {status['registered_agents']} 个Agent")
    
    print("\n📊 Agent详情:")
    for agent_id, details in status['agent_details'].items():
        print(f"   - {agent_id}: {details['type']}")
        
except Exception as e:
    print(f"❌ 状态检查失败: {e}")
    exit(1)

print("\n🎉 框架验证完成!")
print("\n📖 下一步:")
print("   1. 运行完整演示: python3 hybrid_research_framework.py")
print("   2. 查看高级示例: python3 advanced_example.py")
print("   3. 阅读文档: cat README.md")