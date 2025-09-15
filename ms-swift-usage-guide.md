# ms-swift 使用指南

## 📋 概述

ms-swift 是 ModelScope 社区开发的强大机器学习框架，专门用于大语言模型（LLM）和多模态大模型（MLLM）的微调和部署。

### 🎯 支持的模型
- **500+ 大语言模型**：Qwen3、Llama4、GLM4.5、InternLM3、DeepSeek-R1 等
- **200+ 多模态大模型**：Qwen2.5-VL、InternVL3.5、Llava、GLM4v、Phi4 等

## 🚀 快速开始

### 1. 环境准备

#### 系统要求
- Python 3.8 或以上版本
- CUDA 支持的 GPU（推荐）
- 充足的内存和存储空间

#### 安装依赖
```bash
# 创建虚拟环境
conda create -n ms-swift python=3.9
conda activate ms-swift

# 安装 PyTorch（根据你的 CUDA 版本选择）
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### 2. 安装 ms-swift

```bash
# 方法1：从 PyPI 安装（推荐）
pip install ms-swift[all]

# 方法2：从源码安装
git clone https://github.com/modelscope/ms-swift.git
cd ms-swift
pip install -e .[all]
```

### 3. 验证安装

```bash
# 检查版本
swift --version

# 查看支持的模型列表
swift list-models
```

## 🔧 基本使用

### 模型微调（Fine-tuning）

#### 基础微调示例
```bash
# 使用 LoRA 方法微调 Qwen2.5-7B-Instruct
CUDA_VISIBLE_DEVICES=0 swift sft \
    --model Qwen/Qwen2.5-7B-Instruct \
    --train_type lora \
    --dataset 'AI-ModelScope/alpaca-gpt4-data-zh#1000' \
    --torch_dtype bfloat16 \
    --num_train_epochs 3 \
    --per_device_train_batch_size 2 \
    --learning_rate 1e-4 \
    --lora_rank 8 \
    --lora_alpha 32 \
    --target_modules all-linear \
    --gradient_accumulation_steps 8 \
    --max_length 2048 \
    --output_dir ./output \
    --logging_steps 10
```

#### 参数说明
- `--model`: 模型名称或路径
- `--train_type`: 训练类型（lora, full, freeze 等）
- `--dataset`: 训练数据集
- `--torch_dtype`: 数据类型（float16, bfloat16）
- `--lora_rank`: LoRA 秩大小
- `--lora_alpha`: LoRA alpha 参数
- `--target_modules`: 目标模块

### 模型推理

#### 基础推理
```bash
# 使用微调后的模型进行推理
CUDA_VISIBLE_DEVICES=0 swift infer \
    --adapters ./output/checkpoint-xxx \
    --stream true \
    --temperature 0.7 \
    --max_new_tokens 2048
```

#### 批量推理
```bash
swift infer \
    --adapters ./output/checkpoint-xxx \
    --eval_dataset path/to/test_data.json \
    --output_path results.json
```

### 模型部署

#### 启动推理服务
```bash
# 启动 HTTP 服务
swift deploy \
    --adapters ./output/checkpoint-xxx \
    --port 8000 \
    --host 0.0.0.0
```

#### 使用 API
```python
import requests

response = requests.post(
    "http://localhost:8000/v1/chat/completions",
    json={
        "model": "default",
        "messages": [{"role": "user", "content": "你好！"}],
        "temperature": 0.7,
        "max_tokens": 100
    }
)
print(response.json())
```

## 🎨 Web UI 使用

### 启动 Web 界面
```bash
# 启动训练 Web UI
swift web-ui

# 启动推理 Web UI
swift web-ui --tab infer
```

访问 `http://localhost:7860` 即可使用图形界面进行模型微调和推理。

## 📊 高级功能

### 1. 多模态模型微调

```bash
# 微调多模态模型（如 Qwen2-VL）
swift sft \
    --model Qwen/Qwen2-VL-7B-Instruct \
    --dataset 'AI-ModelScope/LaTeX_OCR#1000' \
    --train_type lora \
    --torch_dtype bfloat16
```

### 2. 人类对齐训练

```bash
# DPO 训练
swift rlhf \
    --rlhf_type dpo \
    --model ./output/checkpoint-xxx \
    --dataset 'AI-ModelScope/stack-exchange-paired#1000'
```

### 3. 模型量化

```bash
# GPTQ 量化
swift export \
    --adapters ./output/checkpoint-xxx \
    --quant_method gptq \
    --quant_bits 4
```

### 4. 模型评估

```bash
# 评估模型性能
swift eval \
    --model ./output/checkpoint-xxx \
    --eval_dataset ceval \
    --eval_limit 100
```

## 💡 最佳实践

### 1. 数据准备
- 确保数据格式正确（支持 JSON、CSV 等）
- 数据质量比数量更重要
- 适当的数据预处理和清洗

### 2. 超参数调优
```bash
# 推荐的 LoRA 参数
--lora_rank 8-64        # 根据模型大小调整
--lora_alpha 16-128     # 通常是 rank 的 2-4 倍
--learning_rate 1e-4    # 起始学习率
--warmup_ratio 0.03     # 预热比例
```

### 3. 内存优化
```bash
# 使用梯度检查点节省内存
--gradient_checkpointing true

# 使用 DeepSpeed ZeRO
--deepspeed_config_path zero2.json
```

### 4. 监控训练过程
```bash
# 启用 wandb 日志记录
--logging_dir ./logs
--report_to wandb
```

## 🔍 常见问题

### Q1: 内存不足怎么办？
- 减少 `batch_size` 和 `max_length`
- 使用 `gradient_checkpointing`
- 考虑使用 QLoRA（量化 LoRA）

### Q2: 训练速度慢？
- 使用多 GPU 训练
- 启用混合精度训练（`--torch_dtype bfloat16`）
- 使用更高效的优化器

### Q3: 如何选择合适的数据集？
- 确保数据与目标任务相关
- 平衡数据集大小和质量
- 考虑使用数据增强技术

## 📚 更多资源

- [官方文档](https://github.com/modelscope/ms-swift)
- [模型列表](https://github.com/modelscope/ms-swift/blob/main/docs/source/LLM/支持的模型和数据集.md)
- [最佳实践](https://github.com/modelscope/ms-swift/tree/main/examples)
- [社区讨论](https://github.com/modelscope/ms-swift/discussions)

## 🤝 获得帮助

如果遇到问题，可以：
1. 查看官方文档和 FAQ
2. 在 GitHub Issues 中搜索相关问题
3. 提交新的 Issue 描述问题
4. 参与社区讨论

---

**注意**：使用前请确保遵守相关模型的使用协议和法律法规。