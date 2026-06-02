from core.claude_client import ask_claude
from core.memory import log_agent
from datetime import datetime

class BaseAgent:
    """Agent แม่แบบ — ทุก Agent ใน 9CJ Corp inherit จากนี้"""

    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role

    def think(self, prompt: str, system: str = "") -> str:
        """ส่ง prompt ไปให้ Claude แล้วเก็บ log"""
        if not system:
            system = self._default_system()
        result = ask_claude(prompt, system=system)
        log_agent(self.name, prompt[:80], result[:120])
        return result

    def _default_system(self) -> str:
        return (
            f"You are {self.name}, the {self.role} of 9CJ Corp. "
            "Be concise, analytical, and decisive. "
            "Always respond in Thai unless the user writes in English."
        )

    def status(self) -> dict:
        return {
            "agent": self.name,
            "role": self.role,
            "online": True,
            "timestamp": datetime.now().isoformat(),
        }
