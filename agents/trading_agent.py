import os
from agents.base_agent import BaseAgent
from core.memory import save_trade

RISK_PER_TRADE = float(os.getenv("RISK_PER_TRADE", "0.01"))
INITIAL_BALANCE = float(os.getenv("INITIAL_BALANCE", "10000"))

class TradingAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ARIA",
            role="Chief Trading Officer"
        )

    def _default_system(self) -> str:
        return (
            "You are ARIA, the trading AI of 9CJ Corp specializing in XAU/USD (Gold). "
            "Analyze price data and give structured trade signals. "
            "Always respond with: Decision (APPROVE/REJECT), Direction (BUY/SELL/WAIT), "
            "Entry price, Stop Loss, Take Profit, Risk/Reward ratio, and brief reason. "
            "Be concise. Respond in Thai."
        )

    def analyze(self, price: float, context: str = "") -> dict:
        """วิเคราะห์ราคาและสร้าง trade signal"""
        prompt = (
            f"ราคา XAU/USD ปัจจุบัน: ${price}\n"
            f"{context}\n"
            "วิเคราะห์และให้สัญญาณเทรด"
        )
        raw = self.think(prompt)
        return {"agent": self.name, "raw": raw, "price": price}

    def calc_lot(self, balance: float, entry: float, sl: float) -> float:
        """คำนวณขนาด lot จาก risk management"""
        risk_amount = balance * RISK_PER_TRADE
        pip_distance = abs(entry - sl)
        if pip_distance == 0:
            return 0.01
        lot = risk_amount / (pip_distance * 10)
        return round(max(0.01, min(lot, 5.0)), 2)
