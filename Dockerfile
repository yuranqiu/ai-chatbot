# 第一阶段：构建阶段 (Build Stage)
FROM python:3.12-slim AS builder

# 安装 uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# 设置工作目录
WORKDIR /app

# 复制依赖文件
COPY pyproject.toml uv.lock ./

# 安装依赖到项目目录（不安装项目本身）
RUN uv sync --frozen --no-install-project --no-dev

# 第二阶段：运行阶段 (Runtime Stage)
FROM python:3.12-slim

WORKDIR /app

# 从构建阶段复制安装好的虚拟环境
COPY --from=builder /app/.venv /app/.venv
# 复制源代码
COPY app/ /app/app/

# 设置环境变量，确保使用虚拟环境中的 python 和库
ENV PATH="/app/.venv/bin:$PATH"
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 暴露端口 (FastAPI 默认 8000)
EXPOSE 8000

# 启动命令
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]