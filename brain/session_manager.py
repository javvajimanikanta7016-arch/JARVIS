class SessionManager:

    def __init__(self):
        self.current = None

    def start(self, session_type, **data):
        self.current = {
            "type": session_type,
            "status": "active",
            **data
        }

    def pause(self):
        if self.current:
            self.current["status"] = "paused"

    def resume(self):
        if self.current:
            self.current["status"] = "active"

    def clear(self):
        self.current = None

    def get(self):
        return self.current

    def is_active(self):
        return (
            self.current is not None
            and self.current["status"] == "active"
        )

    def is_paused(self):
        return (
            self.current is not None
            and self.current["status"] == "paused"
        )