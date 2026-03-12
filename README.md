# AI 问答机器人

一个基于 FastAPI + OpenAI API 的智能问答机器人，完整学习软件开发全流程。

## 项目简介

本项目是一个**轻量级 AI 问答机器人**，不仅学习 LLM API 调用，更注重**软件开发流程**的训练。

## 技术栈

- **后端框架**：FastAPI
- **LLM 集成**：OpenAI API (GPT-3.5 / GPT-4)
- **异步处理**：asyncio
- **配置管理**：pydantic-settings
- **测试**：pytest
- **部署**：Docker

## 软件开发流程（本项目重点）

```
需求分析 → 设计 → 开发 → 测试 → 代码评审 → 部署
```

每关卡都会训练一个完整的开发流程环节：

| 关卡 | 流程重点 |
|------|----------|
| 1 | 需求分析 + 设计 + 开发 + 测试 + 代码评审 |
| 2 | 需求分析 + 设计 + 开发 + 测试 + 代码评审 |
| 3 | 需求分析 + 设计 + 开发 + 测试 + 代码评审 |
| 4 | 需求分析 + 设计 + 开发 + 测试 + 代码评审 |
| 5 | 需求分析 + 设计 + 开发 + 测试 + 代码评审 |
| 6 | 完整流程 + 部署 |

## 项目结构

```
ai-chatbot/
├── app/
│   ├── main.py           # 应用入口
│   ├── api/
│   │   └── routes.py     # API 路由
│   ├── core/
│   │   └── config.py     # 配置管理
│   ├── models/
│   │   └── schemas.py    # 数据模型
│   └── services/
│       ├── openai_service.py  # OpenAI 服务
│       ├── session_service.py # 会话管理
│       └── prompt_service.py  # 提示词服务
├── docs/
│   └── SPEC.md           # 需求规格文档
├── tests/
│   └── test_basic.py     # 单元测试
├── .env                  # 环境变量
├── requirements.txt
├── Dockerfile
└── README.md
```

## 功能特性

- ✅ 智能问答
- ✅ 多轮对话
- ✅ Prompt 工程
- ✅ 角色扮演
- ✅ 流式响应
- ✅ 会话管理

## 快速开始

```bash
# 1. 克隆项目
git clone https://github.com/your-username/ai-chatbot.git
cd ai-chatbot

# 2. 创建虚拟环境
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 配置环境变量
copy .env.example .env
# 编辑 .env 填入你的 API Key

# 5. 运行项目
uvicorn app.main:app --reload

# 6. 访问文档
# http://localhost:8000/docs
```

## 环境变量

```env
APP_NAME=AI Chatbot
OPENAI_API_KEY=your-openai-api-key
DEFAULT_MODEL=gpt-3.5-turbo
MAX_TOKENS=1000
TEMPERATURE=0.7
```

## API 示例

### 发送消息

```bash
curl -X POST "http://localhost:8000/api/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "你好，请介绍一下自己", "session_id": "default"}'
```

### 流式对话

```bash
curl -X POST "http://localhost:8000/api/chat/stream" \
  -H "Content-Type: application/json" \
  -d '{"message": "给我讲个故事", "session_id": "default"}'
```

## 学习路线

本项目分为 **6 个关卡**，难度逐步提升：

| 关卡 | 主题 | 难度 |
|------|------|------|
| 1 | FastAPI 基础 + 项目骨架 | ⭐ |
| 2 | OpenAI API 集成与调用 | ⭐⭐ |
| 3 | 多轮对话与会话管理 | ⭐⭐⭐ |
| 4 | Prompt Engineering | ⭐⭐⭐ |
| 5 | 流式响应实现 | ⭐⭐⭐⭐ |
| 6 | 错误处理 + 测试 + 部署 | ⭐⭐⭐⭐⭐ |

详细任务说明见 [tasks](./tasks.md)。

## 预期成果

完成本项目后，你将掌握：

- ✅ FastAPI 完整开发流程
- ✅ 规范的软件开发流程
- ✅ OpenAI API 集成与调用
- ✅ Prompt Engineering 最佳实践
- ✅ 会话状态管理
- ✅ 流式响应实现
- ✅ 单元测试编写
- ✅ Docker 部署
- ✅ 完整的简历项目经历

## 贡献

欢迎提交 Issue 和 Pull Request！

## 许可证

MIT License
