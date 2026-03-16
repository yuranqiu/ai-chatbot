import logging
import sys
from pathlib import Path
from logging.handlers import RotatingFileHandler

# 创建日志目录，确保 logs 文件夹存在
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

# 统一的日志输出格式
LOG_FORMAT = "%(asctime)s - %(levelname)s - [%(name)s] - %(message)s"


def setup_logger(name: str):
    """配置并返回一个带有控制台和文件输出的日志记录器"""
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # 避免重复添加处理器
    if logger.handlers:
        return logger

    # 配置控制台 (Stdout) 输出
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(logging.Formatter(LOG_FORMAT))
    logger.addHandler(console_handler)

    # 配置滚动文件输出：单个文件最大 5MB，保留最近 3 个备份
    file_handler = RotatingFileHandler(
        LOG_DIR / "app.log", maxBytes=5 * 1024 * 1024, backupCount=3, encoding="utf-8"
    )
    file_handler.setFormatter(logging.Formatter(LOG_FORMAT))
    logger.addHandler(file_handler)

    return logger


# 导出全局默认 logger
logger = setup_logger("lite-chat")
