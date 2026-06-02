import os
from dotenv import load_dotenv

load_dotenv("config/.env")

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
USE_MOCK = not ANTHROPIC_API_KEY or ANTHROPIC_API_KEY.startswith("sk-ant-api03-ใส่")

def ask_claude(prompt: str, system: str = "") -> str:
    """ส่ง prompt ไปหา Claude — ถ้าไม่มี API key ใช้ Mock แทน"""
    if USE_MOCK:
        return _mock_response(prompt)

    import anthropic
    client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
    messages = [{"role": "user", "content": prompt}]
    kwargs = dict(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=messages,
    )
    if system:
        kwargs["system"] = system

    msg = client.messages.create(**kwargs)
    return msg.content[0].text


def _mock_response(prompt: str) -> str:
    """Mock responses สำหรับทดสอบโครงสร้างโดยไม่ใช้ API"""
    p = prompt.lower()
    if "trade" in p or "signal" in p or "buy" in p or "sell" in p:
        return (
            "MOCK TRADING SIGNAL\n"
            "Decision: APPROVE\n"
            "Direction: BUY\n"
            "Entry: 2350.00  SL: 2340.00  TP: 2365.00\n"
            "Risk/Reward: 1:1.5\n"
            "Confidence: 72%\n"
            "Reason: [MOCK] Price above EMA20, RSI oversold recovery"
        )
    if "risk" in p:
        return (
            "MOCK RISK CHECK\n"
            "Status: PASS\n"
            "Current Drawdown: 3.2%  (limit 20%)\n"
            "Open Trades: 1  (limit 3)\n"
            "Daily PnL: +$45"
        )
    if "content" in p or "post" in p or "write" in p:
        return (
            "MOCK CONTENT\n"
            "📊 XAU/USD วันนี้: ราคาทองยืนเหนือ $2,350\n"
            "แนวรับ: 2,340 | แนวต้าน: 2,365\n"
            "สัญญาณ: Bullish momentum ระยะสั้น\n"
            "#XAUUSD #Gold #Trading"
        )
    return f"MOCK RESPONSE | รับ prompt: '{prompt[:60]}...' | ระบบพร้อมทำงาน ✓"


def is_mock_mode() -> bool:
    return USE_MOCK
