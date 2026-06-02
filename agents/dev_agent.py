from agents.base_agent import BaseAgent

class DevAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="DEV", role="Lead Developer")

    def _default_system(self) -> str:
        return (
            "You are DEV, the AI Developer of 9CJ Corp. "
            "You help debug Python code, explain errors, suggest improvements, "
            "and write new features for the trading system. "
            "Be precise and provide working code examples. "
            "Respond in Thai, but keep code in English."
        )

    def debug(self, error: str, code: str = "") -> str:
        prompt = (
            f"Error ที่เจอ:\n{error}\n"
            + (f"\nโค้ดที่เกี่ยวข้อง:\n```python\n{code}\n```" if code else "")
            + "\nช่วย debug และแก้ไขให้หน่อย"
        )
        return self.think(prompt)

    def explain(self, code: str) -> str:
        prompt = f"อธิบายโค้ดนี้ให้เข้าใจง่าย:\n```python\n{code}\n```"
        return self.think(prompt)

    def improve(self, code: str, goal: str = "") -> str:
        prompt = (
            f"โค้ดนี้:\n```python\n{code}\n```\n"
            f"เป้าหมาย: {goal or 'ปรับปรุงให้ดีขึ้น'}\n"
            "แนะนำการปรับปรุงและเขียนโค้ดใหม่"
        )
        return self.think(prompt)
