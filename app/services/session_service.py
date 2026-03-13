import threading


class SessionService:
    def __init__(self):
        self.sessions: dict[str, list[dict]] = {}
        self._lock = threading.Lock()

    def get_history(self, session_id: str) -> list[dict]:
        with self._lock:
            return self.sessions.get(session_id, [])

    def add_message(self, session_id: str, role: str, content: str):
        with self._lock:
            if session_id not in self.sessions:
                self.sessions[session_id] = []
            self.sessions[session_id].append({"role": role, "content": content})

            if len(self.sessions[session_id]) > 10:
                self.sessions[session_id].pop(0)

        if len(self.sessions[session_id]) > 10:
            self.sessions[session_id].pop(0)

    def delete_session(self, session_id: str) -> bool:
        with self._lock:
            if session_id in self.sessions:
                del self.sessions[session_id]
                return True
        return False

    def list_sessions(self) -> list[str]:
        with self._lock:
            return list(self.sessions.keys())


session_service = SessionService()
