# 🦙 LLaMA-Factory 完整教程指南

<div align="center">

![LLaMA-Factory Logo](https://img.shields.io/badge/LLaMA--Factory-Tutorial-blue?style=for-the-badge&logo=python)
[![GitHub stars](https://img.shields.io/github/stars/leslie89757/llama-factory-tutorials.svg?style=flat-square&label=Star&maxAge=3600)](https://github.com/leslie89757/llama-factory-tutorials/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/leslie89757/llama-factory-tutorials.svg?style=flat-square&label=Fork&maxAge=3600)](https://github.com/leslie89757/llama-factory-tutorials/network/members)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**🚀 最全面的 LLaMA-Factory 中文教程 | 从入门到精通 | 理论+实战+项目**

[**📚 开始学习**](#-快速开始) | [**🎯 教程目录**](#-教程目录) | [**💡 特色亮点**](#-特色亮点) | [**🤝 参与贡献**](#-参与贡献)

</div>

---

## 📖 项目简介

本项目是一个**全面深入的 LLaMA-Factory 学习教程**，专为想要掌握大模型微调技术的开发者和研究者设计。通过 **10 个章节** 的系统性学习，您将从零基础成长为大模型微调专家。

### 🎯 适用人群

- 🔰 **初学者**: 想要入门大模型微调的开发者
- ⚡ **进阶者**: 希望深入理解 RLHF、DPO 等技术的工程师  
- 🚀 **专家级**: 需要企业级部署方案的技术架构师
- 🎓 **学者**: 专注于大模型理论研究的科研人员

---

## ✨ 特色亮点

### 🎨 内容特色

| 特色 | 描述 |
|------|------|
| **🔥 最新技术** | 涵盖2025年最前沿的微调算法（DPO、LoRA、RLHF等） |
| **📈 从零到一** | 完整的学习路径，适合不同水平的学习者 |
| **💻 实战为主** | 每个概念都有完整的代码实现和运行示例 |
| **🇨🇳 中文详解** | 深入浅出的中文讲解，理论与实践并重 |
| **🏭 企业级** | 真实的工业场景案例和部署方案 |

### 🛠 技术优势

- ✅ **支持 Qwen API**: 集成通义千问 API，降低使用成本
- ✅ **模型丰富**: 支持100+ 开源大模型微调
- ✅ **算法前沿**: 包含 GaLore、DoRA、FlashAttention-2 等最新技术
- ✅ **部署完整**: 从训练到部署的全流程解决方案
- ✅ **性能优化**: 深度的性能调优和最佳实践

---

## 🚀 快速开始

### 环境要求

```bash
# Python 环境
Python >= 3.8
CUDA >= 11.8 (推荐)
PyTorch >= 2.0

# 硬件建议
GPU: RTX 3090 / RTX 4090 / A100 (推荐)
内存: >= 32GB
```

### 一键安装

```bash
# 克隆项目
git clone https://github.com/leslie89757/llama-factory-tutorials.git
cd llama-factory-tutorials

# 安装依赖
pip install -r requirements.txt

# 启动 Jupyter Notebook
jupyter notebook
```

### 5分钟快速体验

```python
# 在第一个教程中，您将学会：
from llamafactory import LlamaFactory

# 1. 加载预训练模型
model = LlamaFactory.load_model("qwen-7b")

# 2. 准备训练数据  
dataset = LlamaFactory.load_dataset("alpaca_zh")

# 3. 一键开始微调
model.fine_tune(dataset, method="lora")

# 4. 部署推理服务
model.deploy()
```

---

## 📚 教程目录

<details>
<summary>🎯 <b>完整教程导览</b> (点击展开)</summary>

### 🌟 基础入门篇

| 章节 | 标题 | 核心内容 | 难度 |
|------|------|----------|------|
| **第1章** | [LLaMA-Factory 简介与环境搭建](./01_introduction_and_setup.ipynb) | 架构原理、环境配置、Qwen API集成 | 🟢 入门 |
| **第2章** | [数据预处理与格式化](./02_data_preprocessing.ipynb) | 数据清洗、格式转换、质量评估 | 🟢 入门 |
| **第3章** | [模型微调基础概念](./03_fine_tuning_basics.ipynb) | 微调原理、PEFT技术、策略选择 | 🟡 基础 |

### ⚡ 核心技术篇

| 章节 | 标题 | 核心内容 | 难度 |
|------|------|----------|------|
| **第4章** | [SFT监督微调实战](./04_supervised_fine_tuning.ipynb) | 指令微调、对话训练、监控调优 | 🟡 基础 |
| **第5章** | [LoRA与QLoRA技术详解](./05_lora_and_qlora.ipynb) | 低秩适配、量化微调、内存优化 | 🟠 进阶 |
| **第6章** | [RLHF人类反馈强化学习](./06_rlhf_training.ipynb) | 奖励建模、PPO训练、偏好对齐 | 🔴 高级 |
| **第7章** | [DPO直接偏好优化](./07_dpo_training.ipynb) | 直接偏好学习、算法对比、数据构建 | 🔴 高级 |

### 🚀 实战应用篇

| 章节 | 标题 | 核心内容 | 难度 |
|------|------|----------|------|
| **第8章** | [模型部署与推理](./08_model_deployment.ipynb) | 模型导出、推理加速、API服务 | 🟠 进阶 |
| **第9章** | [高级优化技术](./09_advanced_optimization.ipynb) | 前沿算法、多模态训练、分布式优化 | 🔴 高级 |
| **第10章** | [实际项目案例分析](./10_real_world_projects.ipynb) | 企业案例、性能评估、问题解决 | 🔴 高级 |

</details>

### 🗺 学习路径建议

```mermaid
graph TD
    A[🔰 新手入门] --> B[第1-2章: 基础环境]
    B --> C[第4章: SFT微调]
    C --> D[第8章: 模型部署]
    
    E[⚡ 技术进阶] --> F[第3章: 微调理论]
    F --> G[第5章: LoRA技术]
    G --> H[第7章: DPO优化]
    H --> I[第9章: 高级优化]
    
    J[🚀 专家级] --> K[第6章: RLHF训练]
    K --> L[第10章: 企业案例]
    L --> M[源码深度分析]
```

---

## 🎯 核心特性

### 🔥 支持的模型

<div align="center">

| **中文模型** | **英文模型** | **多模态模型** |
|:---:|:---:|:---:|
| 🇨🇳 Qwen / Qwen2 | 🇺🇸 LLaMA / LLaMA2 | 👁 LLaVA |
| 🇨🇳 ChatGLM3/4 | 🇺🇸 Mistral / Mixtral | 👁 Qwen-VL |
| 🇨🇳 Baichuan2 | 🇺🇸 Gemma | 👁 CogVLM |
| 🇨🇳 Yi / DeepSeek | 🇺🇸 Phi-3 | 👁 InternVL |

</div>

### ⚡ 训练方法

- **🎯 SFT**: 监督微调，提升指令跟随能力
- **🚀 LoRA**: 低秩适配，高效参数微调
- **🧠 RLHF**: 人类反馈强化学习，价值观对齐
- **💎 DPO**: 直接偏好优化，简化训练流程
- **🔥 新算法**: GaLore、DoRA、LongLoRA 等

### 🛠 实用工具

- **📊 WebUI**: 可视化训练界面
- **⚡ 推理加速**: vLLM、SGLang 支持
- **📈 监控**: TensorBoard、WandB 集成
- **🔄 模型转换**: 多格式导出支持

---

## 📊 性能对比

<div align="center">

| 微调方法 | 训练时间 | 内存占用 | 效果保持 | 适用场景 |
|---------|---------|----------|----------|----------|
| **Full Fine-tune** | 🔴 最慢 | 🔴 最高 | 🟢 最好 | 充足资源 |
| **LoRA** | 🟡 中等 | 🟢 较低 | 🟡 良好 | **推荐** |
| **QLoRA** | 🟢 快速 | 🟢 最低 | 🟡 良好 | 资源受限 |
| **DoRA** | 🟡 中等 | 🟡 中等 | 🟢 优秀 | 平衡选择 |

</div>

---

## 💡 使用示例

### 基础微调示例

```python
from llamafactory import LlamaFactory

# 配置 Qwen API
config = {
    "model_name": "qwen-7b-chat",
    "api_key": "sk-9e4576c661f2409d98431160730513d9",
    "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1"
}

# 加载模型和数据
factory = LlamaFactory(config)
model = factory.load_model()
dataset = factory.prepare_dataset("./data/custom_data.json")

# LoRA 微调
training_args = {
    "learning_rate": 5e-5,
    "num_epochs": 3,
    "lora_rank": 16,
    "lora_alpha": 32
}

model.train(dataset, method="lora", **training_args)
```

### 高级 RLHF 训练

```python
# RLHF 三阶段训练
from llamafactory.rlhf import RLHFTrainer

trainer = RLHFTrainer(model_path="qwen-7b-sft")

# 阶段1: SFT
trainer.supervised_fine_tune(sft_dataset)

# 阶段2: 奖励模型训练  
trainer.train_reward_model(preference_dataset)

# 阶段3: PPO 强化学习
trainer.ppo_training(prompts_dataset)
```

---

## 🔧 环境配置

### Qwen API 配置

```python
# config/qwen_config.py
QWEN_CONFIG = {
    "api_key": "sk-9e4576c661f2409d98431160730513d9",
    "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
    "model": "qwen-turbo",
    "temperature": 0.7,
    "max_tokens": 2048
}
```

### ModelScope 模型下载

```bash
# 下载 Qwen 模型到本地
from modelscope import snapshot_download

model_dir = snapshot_download(
    'qwen/Qwen-7B-Chat',
    cache_dir='./models',
    revision='v1.0.0'
)
```

---

## 📈 项目统计

<div align="center">

![GitHub stats](https://github-readme-stats.vercel.app/api?username=leslie89757&show_icons=true&theme=radical)

| 📊 统计 | 📈 数量 |
|---------|---------|
| **教程章节** | 10 个完整章节 |
| **代码示例** | 200+ 实战代码 |
| **支持模型** | 100+ 开源模型 |
| **训练方法** | 8 种主流方法 |

</div>

---

## 🤝 参与贡献

我们欢迎各种形式的贡献！

### 📝 如何贡献

1. **🍴 Fork** 本项目
2. **🌟 创建特性分支** (`git checkout -b feature/AmazingFeature`)
3. **✨ 提交修改** (`git commit -m 'Add some AmazingFeature'`)
4. **🚀 推送分支** (`git push origin feature/AmazingFeature`)
5. **🔄 创建 Pull Request**

### 🎁 贡献类型

- 📚 **教程改进**: 完善教程内容，修复错误
- 💻 **代码示例**: 添加新的实战案例
- 🐛 **Bug修复**: 报告和修复问题
- 📖 **文档优化**: 改进文档结构和可读性
- 🌟 **新特性**: 添加新的功能和算法

---

## 📞 联系方式

<div align="center">

| 联系方式 | 信息 |
|---------|------|
| **👤 作者** | leslie |
| **📧 邮箱** | leslie89757@126.com |
| **💬 微信** | leslie89757 |
| **🐙 GitHub** | [@leslie89757](https://github.com/leslie89757) |

</div>

---

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=leslie89757/llama-factory-tutorials&type=Date)](https://star-history.com/#leslie89757/llama-factory-tutorials&Date)

---

## 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

---

## 🙏 致谢

感谢以下项目和社区的支持：

- [LLaMA-Factory](https://github.com/hiyouga/LLaMA-Factory) - 优秀的微调框架
- [Transformers](https://github.com/huggingface/transformers) - HuggingFace 生态
- [Qwen](https://tongyi.aliyun.com/) - 阿里云通义千问
- [ModelScope](https://modelscope.cn/) - 魔搭社区

---

<div align="center">

**🌟 如果这个项目对您有帮助，请给我们一个 Star！**

[![GitHub stars](https://img.shields.io/github/stars/leslie89757/llama-factory-tutorials?style=social)](https://github.com/leslie89757/llama-factory-tutorials/stargazers)

**📢 持续更新中，欢迎关注最新内容！**

</div>