# LiteChat - 生产级异步 AI 问答助手

LiteChat 是一款基于 **FastAPI** 和 **OpenAI Async SDK** 构建的高性能、通用型 AI 问答机器人。它不仅支持标准的多轮对话，还集成了流式响应 (SSE)、提示词工程 (Prompt Engineering) 以及严格的参数校验与错误处理机制。

## 🌟 核心特性

- ⚡ **异步流式响应**: 基于 Server-Sent Events (SSE) 技术，实现毫秒级的“蹦字”体验。
- 🎭 **智能角色扮演**: 内置程序员、老师、翻译专家、心理咨询师等多种角色预设。
- 🧠 **提示词模板**: 提供 `explain` (解释)、`summarize` (总结)、`translate` (翻译) 等预设模板。
- 💾 **会话状态管理**: 自动维护多轮对话上下文，支持会话历史查询与隔离。
- 🛡️ **生产级健壮性**: 
  - 严格的 Pydantic 数据校验 (温度、Token 范围、消息长度)。
  - 完善的异常处理 (API 密钥失效、频率限制、网络超时)。
  - GitHub Actions 自动化 CI/CD 流程。
- 🐳 **容器化支持**: 完美支持 Docker 与 Docker Compose 一键部署。

## 🛠️ 技术栈

- **后端框架**: FastAPI (Python 3.12+)
- **LLM 集成**: OpenAI Async SDK (GPT-4o / GPT-3.5-Turbo)
- **环境管理**: uv (高性能 Python 包管理工具)
- **代码规范**: Black / MyPy
- **容器化**: Docker / Docker Compose

## 🚀 快速开始

### 1. 克隆与环境准备
```bash
git clone https://github.com/yuranqiu/ai-chatbot.git
cd ai-chatbot
# 建议使用 uv
uv sync
```

### 2. 配置环境变量
复制 `.env.example` 为 `.env` 并填写你的 OpenAI 配置：
```env
APP_NAME=LiteChat
OPENAI_API_KEY=sk-xxxx
DEFAULT_MODEL=gpt-3.5-turbo
BASE_URL=https://api.openai.com/v1
```

### 3. 运行应用
```bash
uv run uvicorn app.main:app --reload
```
访问 `http://localhost:8000/docs` 查看交互式 API 文档。

## 📖 API 概览

| 接口 | 方法 | 功能 |
| :--- | :--- | :--- |
| `/api/chat` | POST | 基础多轮对话 |
| `/api/chat/stream` | POST | SSE 流式对话 |
| `/api/chat/with-prompt` | POST | 基于模板/角色的增强对话 |
| `/api/sessions/{id}/history`| GET | 获取历史聊天记录 |
| `/api/prompts/roles` | GET | 获取内置角色列表 |

## 🧪 自动化测试

项目包含完善的 Mock 测试与参数校验测试：
```bash
uv run pytest tests/ -v
```

## 📄 许可证

本项目采用 MIT 许可证。
