import threading


class SessionService:
    """会话管理服务：内存中存储并管理各会话的对话历史"""

    def __init__(self):
        self.sessions: dict[str, list[dict]] = {}
        # 引入线程锁，保证在并发访问下操作会话字典是安全的
        self._lock = threading.Lock()

    def get_history(self, session_id: str) -> list[dict]:
        """获取指定会话的历史消息列表（返回副本以防外部修改）"""
        with self._lock:
            # 使用 list() 创建副本，避免返回原始引用
            return list(self.sessions.get(session_id, []))

    def add_message(self, session_id: str, role: str, content: str):
        """向指定会话追加一条消息，并维持历史记录长度"""
        with self._lock:
            if session_id not in self.sessions:
                self.sessions[session_id] = []
            self.sessions[session_id].append({"role": role, "content": content})

            # 限制单个会话的历史长度，避免占用过多内存和 Token
            if len(self.sessions[session_id]) > 20:
                self.sessions[session_id].pop(0)

    def delete_session(self, session_id: str) -> bool:
        """删除指定会话的所有记录"""
        with self._lock:
            if session_id in self.sessions:
                del self.sessions[session_id]
                return True
        return False

    def list_sessions(self) -> list[str]:
        """列出当前内存中所有的会话 ID"""
        with self._lock:
            return list(self.sessions.keys())


# 全局单例会话服务
session_service = SessionService()
