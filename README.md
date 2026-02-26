# DocuMind AI - Python Service

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0-red.svg)](https://pytorch.org/)

**DocuMind AI** 核心智能服务，提供文档 OCR 解析、向量化嵌入、RAG 检索增强、LLM 对话调度等 AI 能力。

## 🚀 项目愿景

打造开箱即用、高性能、可扩展的智能文档处理平台，解决企业在文档管理、知识检索、智能问答等场景下的核心痛点。

## 📂 仓库结构

本项目采用多仓库管理模式，核心仓库如下：

| 仓库名称 | 说明 | 技术栈 |
| :--- | :--- | :--- |
| **[DocuMind-AI-Main](https://github.com/q941299664/DocuMind-AI-Main)** | 主仓库 | 项目文档、部署脚本、公共资源 |
| **[DocuMind-AI-Backend](https://github.com/q941299664/DocuMind-AI-Backend)** | 后端服务 | Java 21, Spring Cloud Alibaba, Nacos, MySQL, Redis |
| **[DocuMind-AI-Frontend](https://github.com/q941299664/DocuMind-AI-Frontend)** | 前端应用 | React 18, TypeScript, Vite, Ant Design, Tailwind CSS |
| **[DocuMind-AI-Python](https://github.com/q941299664/DocuMind-AI-Python)** | AI 核心服务 | Python 3.10+, PyTorch, LangChain, OCR, LLM |

## 🏗️ 技术栈

- **语言**: Python 3.10+
- **Web 框架**: FastAPI / Flask
- **深度学习**: PyTorch, Hugging Face Transformers
- **OCR**: PaddleOCR / Tesseract
- **LLM 编排**: LangChain / LlamaIndex
- **向量数据库**: Milvus / FAISS / Elasticsearch
- **工具**: NumPy, Pandas, PDFPlumber, Celery (异步任务)

## 📂 模块功能

- **OCR 解析服务**: 处理扫描件、图片中的文字提取，支持表格识别。
- **文档分块与向量化**: 将长文档切分为语义块，并转换为向量存入数据库。
- **RAG 检索**: 基于用户 query 检索相关文档片段，构建 prompt。
- **LLM 接口**: 统一封装 OpenAI, Azure, Claude, 本地模型 (ChatGLM, Qwen) 的调用接口。

## 🚀 快速启动

### 1. 环境准备

- Python 3.10+
- CUDA Toolkit (如需 GPU 加速)
- 向量数据库 (如 Milvus)

### 2. 创建虚拟环境

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置文件

复制 `.env.example` 为 `.env`，并填入 API Key 和数据库连接信息。

### 5. 启动服务

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
API 文档地址: `http://localhost:8000/docs`

## 🧪 测试与开发

运行单元测试：
```bash
pytest
```

## 🤝 贡献指南

请遵循 PEP 8 代码规范，并确保测试通过。
