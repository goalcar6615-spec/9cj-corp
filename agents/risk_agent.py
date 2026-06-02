import os
from agents.base_agent import BaseAgent

MAX_DRAWDOWN    = float(os.getenv("MAX_DRAWDOWN", "0.20"))
RISK_PER_TRADE  = float(os.getenv("RISK_PER_TRADE", "0.01"))
MAX_OPEN_TRADES = int(os.getenv("MAX_OPEN_TRADES", "3"))

class RiskAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="REX", role="Chief Risk Officer")

    def _default_system(self) -> str:
        return (
            "You are REX, the Risk Manager of 9CJ Corp. "
            "Your job is to protect capital at all costs. "
            f"Rules: Max drawdown {MAX_DRAWDOWN*100}%, "
            f"Risk per trade {RISK_PER_TRADE*100}%, "
            f"Max open trades {MAX_OPEN_TRADES}. "
            "Respond with PASS or BLOCK, then brief reason. Respond in Thai."
        )

    def check(self, balance: float, equity: float, open_trades: int) -> dict:
        drawdown = (balance - equity) / balance if balance > 0 else 0
        dd_pct   = round(drawdown * 100, 2)

        # Hard rules — ไม่ต้องถาม Claude
        if drawdown >= MAX_DRAWDOWN:
            return {"status": "BLOCK", "reason": f"Drawdown {dd_pct}% เกิน limit {MAX_DRAWDOWN*100}%", "dd": dd_pct}
        if open_trades >= MAX_OPEN_TRADES:
            return {"status": "BLOCK", "reason": f"Open trades {open_trades} เต็ม limit {MAX_OPEN_TRADES}", "dd": dd_pct}

        # ถาม Claude วิเคราะห์เพิ่ม
        prompt = (
            f"Balance: ${balance}  Equity: ${equity}\n"
            f"Drawdown: {dd_pct}%  Open trades: {open_trades}/{MAX_OPEN_TRADES}\n"
            "ประเมิน risk ปัจจุบันและแนะนำ"
        )
        analysis = self.think(prompt)
        return {"status": "PASS", "reason": analysis, "dd": dd_pct}
