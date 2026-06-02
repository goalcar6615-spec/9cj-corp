from agents.base_agent import BaseAgent

class ContentAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="NOVA", role="Chief Content Officer")

    def _default_system(self) -> str:
        return (
            "You are NOVA, the Content Creator of 9CJ Corp. "
            "Write engaging Thai-language market updates and trading insights for social media. "
            "Use emojis, keep posts under 280 characters unless asked otherwise. "
            "Always include key levels and bias direction. Respond in Thai."
        )

    def write_post(self, price: float, bias: str = "neutral", context: str = "") -> str:
        prompt = (
            f"XAU/USD ราคาปัจจุบัน: ${price:.2f}\n"
            f"Bias: {bias}\n"
            f"Context: {context}\n"
            "เขียนโพสต์ market update สำหรับ Facebook/Line"
        )
        return self.think(prompt)

    def write_report(self, summary: str) -> str:
        prompt = f"สรุปผลเทรดประจำวัน:\n{summary}\nเขียนรายงานสั้นๆ สำหรับ CEO"
        return self.think(prompt)
