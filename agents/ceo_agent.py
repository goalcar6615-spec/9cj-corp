from agents.base_agent import BaseAgent
from agents.trading_agent import TradingAgent
from agents.risk_agent import RiskAgent
from agents.content_agent import ContentAgent
from agents.dev_agent import DevAgent
from core.memory import save_message, get_messages

class CEOAgent(BaseAgent):
    """CEO Orchestrator — รับคำสั่งจาก user แล้วส่งต่อให้ Agent ที่เหมาะสม"""

    def __init__(self):
        super().__init__(name="CEO", role="Chief Executive Officer")
        self.trading = TradingAgent()
        self.risk    = RiskAgent()
        self.content = ContentAgent()
        self.dev     = DevAgent()

    def _default_system(self) -> str:
        return (
            "You are the CEO AI of 9CJ Corp, an automated trading company. "
            "You manage a team of AI agents: ARIA (Trading), REX (Risk), NOVA (Content), DEV (Developer). "
            "Route user requests to the right agent, synthesize results, and respond clearly. "
            "Always respond in Thai unless user writes in English. Be concise and decisive."
        )

    def _route(self, msg: str) -> str:
        """หา keyword แล้ว route ไปหา agent ที่เหมาะสม"""
        m = msg.lower()
        if any(k in m for k in ["trade","เทรด","ราคา","ซื้อ","ขาย","gold","xau","signal","วิเคราะห์"]):
            return "trading"
        if any(k in m for k in ["risk","ความเสี่ยง","drawdown","loss","เสีย","ขาดทุน"]):
            return "risk"
        if any(k in m for k in ["โพสต์","post","content","เขียน","รายงาน","market update"]):
            return "content"
        if any(k in m for k in ["bug","error","โค้ด","code","debug","แก้","เขียนโค้ด"]):
            return "dev"
        return "ceo"

    def chat(self, user_message: str) -> str:
        """รับข้อความจาก user → route → ตอบ"""
        save_message("user", user_message)

        history = get_messages(limit=6)
        context = "\n".join([f"{m['role'].upper()}: {m['content']}" for m in history[-4:]])
        route   = self._route(user_message)

        # --- delegate to specialist agent ---
        if route == "trading":
            result = self.trading.analyze(2350.0, context=user_message)
            response = f"[ARIA — Trading Agent]\n{result['raw']}"

        elif route == "risk":
            result = self.risk.check(balance=10000, equity=10234, open_trades=1)
            response = f"[REX — Risk Manager]\nStatus: {result['status']}\n{result['reason']}"

        elif route == "content":
            response = f"[NOVA — Content Agent]\n{self.content.write_post(2350.0, context=user_message)}"

        elif route == "dev":
            response = f"[DEV — Developer]\n{self.dev.debug(user_message)}"

        else:
            # CEO ตอบเอง
            prompt = (
                f"ประวัติล่าสุด:\n{context}\n\n"
                f"คำสั่งใหม่: {user_message}\n\n"
                "ตอบในฐานะ CEO ของ 9CJ Corp"
            )
            response = self.think(prompt)

        save_message("assistant", response)
        return response

    def all_status(self) -> list:
        return [
            self.status(),
            self.trading.status(),
            self.risk.status(),
            self.content.status(),
            self.dev.status(),
        ]
