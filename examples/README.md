# ms-swift 示例代码

这个目录包含了使用 ms-swift 框架的实用示例代码。

## 📁 文件说明

### 1. `basic_finetune.py` - 基础微调示例
展示如何使用 ms-swift 进行基础的模型微调。

**功能：**
- 自动配置微调参数
- 运行 LoRA 微调
- 支持微调后的推理测试

**使用方法：**
```bash
python basic_finetune.py
```

**主要特性：**
- 使用 Qwen2.5-7B-Instruct 模型
- LoRA 微调方式，节省显存
- 自动保存检查点
- 支持训练后立即测试

### 2. `batch_inference.py` - 批量推理示例
展示如何使用微调后的模型进行批量推理和交互式推理。

**功能：**
- 批量处理多个问题
- 交互式聊天模式
- 自动创建测试数据
- 结果分析和保存

**使用方法：**
```bash
# 自动查找最新检查点
python batch_inference.py

# 指定检查点路径
python batch_inference.py /path/to/checkpoint
```

**主要特性：**
- 支持批量和交互两种模式
- 自动生成测试数据
- 结果分析和可视化
- 灵活的参数配置

### 3. `deploy_server.py` - 模型部署示例
展示如何将微调后的模型部署为 HTTP API 服务。

**功能：**
- 启动 HTTP 推理服务
- 提供 REST API 接口
- 支持交互式聊天
- 批量测试功能

**使用方法：**
```bash
# 自动查找最新检查点
python deploy_server.py

# 指定检查点路径
python deploy_server.py /path/to/checkpoint
```

**API 接口：**
- `GET /v1/models` - 获取模型列表
- `POST /v1/chat/completions` - 聊天接口

**示例 API 调用：**
```bash
curl -X POST "http://localhost:8000/v1/chat/completions" \
     -H "Content-Type: application/json" \
     -d '{
       "model": "default",
       "messages": [{"role": "user", "content": "你好"}],
       "temperature": 0.7
     }'
```

## 🚀 快速开始

### 1. 环境准备
```bash
# 安装 ms-swift
pip install ms-swift[all]

# 验证安装
swift --version
```

### 2. 运行完整流程
```bash
# 1. 进入示例目录
cd examples

# 2. 运行微调
python basic_finetune.py

# 3. 批量推理测试
python batch_inference.py

# 4. 部署为服务
python deploy_server.py
```

## 📋 使用流程

### 典型的使用流程：

1. **模型微调** (`basic_finetune.py`)
   - 选择基础模型
   - 准备训练数据
   - 配置微调参数
   - 开始训练

2. **效果验证** (`batch_inference.py`)
   - 创建测试数据
   - 批量推理测试
   - 分析结果质量
   - 交互式验证

3. **模型部署** (`deploy_server.py`)
   - 启动推理服务
   - 提供 API 接口
   - 生产环境使用

## ⚙️ 配置说明

### 微调参数配置
```python
config = {
    "model": "Qwen/Qwen2.5-7B-Instruct",     # 基础模型
    "train_type": "lora",                     # 训练类型
    "dataset": "AI-ModelScope/alpaca-gpt4-data-zh#1000",  # 数据集
    "lora_rank": 8,                           # LoRA 秩
    "lora_alpha": 32,                         # LoRA alpha
    "learning_rate": 1e-4,                    # 学习率
    "num_train_epochs": 3,                    # 训练轮数
    "per_device_train_batch_size": 2,         # 批量大小
    "max_length": 2048,                       # 最大长度
}
```

### 推理参数配置
```python
inference_config = {
    "temperature": 0.7,      # 随机性控制
    "max_new_tokens": 1024,  # 最大生成长度
    "top_p": 0.9,           # 核心采样
    "repetition_penalty": 1.1,  # 重复惩罚
}
```

## 🔧 常见问题

### Q1: 内存不足怎么办？
- 减少 `per_device_train_batch_size`
- 减少 `max_length`
- 使用 `gradient_checkpointing`
- 考虑使用 QLoRA

### Q2: 训练速度慢？
- 使用多 GPU 训练
- 启用混合精度 (`torch_dtype: bfloat16`)
- 调整 `gradient_accumulation_steps`

### Q3: 如何自定义数据集？
- 准备 JSON 格式数据
- 包含 `instruction`, `input`, `output` 字段
- 修改脚本中的 `dataset` 参数

### Q4: 如何调整生成质量？
- 调整 `temperature` (0.1-1.0)
- 调整 `top_p` (0.5-1.0)
- 调整 `repetition_penalty` (1.0-1.5)

## 📚 更多资源

- [ms-swift 官方文档](https://github.com/modelscope/ms-swift)
- [模型支持列表](https://github.com/modelscope/ms-swift/blob/main/docs/source/LLM/支持的模型和数据集.md)
- [最佳实践指南](../ms-swift-usage-guide.md)

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进这些示例！