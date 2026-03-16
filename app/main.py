from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api import api_router
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理：处理启动与关闭逻辑"""
    print(f"启动 {settings.app_name}")
    yield
    print(f"{settings.app_name} 关闭")


# 初始化 FastAPI 应用
app = FastAPI(title=settings.app_name, version="1.0.0", lifespan=lifespan)

# 配置跨域中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册 API 路由
app.include_router(api_router, prefix="/api")
