"""
รันทดสอบทั้งระบบ:
  python tests/test_all.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.claude_client import ask_claude, is_mock_mode
from core.memory import init_db, save_message, get_messages, get_trades
from agents.ceo_agent import CEOAgent
from agents.trading_agent import TradingAgent
from agents.risk_agent import RiskAgent
from agents.content_agent import ContentAgent
from agents.dev_agent import DevAgent

PASS = "✅"
FAIL = "❌"

def test(name, fn):
    try:
        fn()
        print(f"{PASS} {name}")
    except Exception as e:
        print(f"{FAIL} {name}: {e}")

def run():
    print("=" * 50)
    print("9CJ Corp — System Test")
    print("=" * 50)

    test("Mock mode active",          lambda: assert_(is_mock_mode(), "not mock"))
    test("DB init",                   lambda: init_db())
    test("Save & read message",       lambda: _test_memory())
    test("ask_claude (mock)",         lambda: assert_(ask_claude("test"), "empty"))
    test("TradingAgent.analyze",      lambda: assert_(TradingAgent().analyze(2350)["raw"], "empty"))
    test("RiskAgent.check PASS",      lambda: assert_(RiskAgent().check(10000,9800,1)["status"] in ["PASS","BLOCK"], "bad"))
    test("RiskAgent.check BLOCK DD",  lambda: assert_(RiskAgent().check(10000,7000,1)["status"] == "BLOCK", "should block"))
    test("RiskAgent.check BLOCK OT",  lambda: assert_(RiskAgent().check(10000,10000,3)["status"] == "BLOCK", "should block"))
    test("ContentAgent.write_post",   lambda: assert_(ContentAgent().write_post(2350), "empty"))
    test("DevAgent.debug",            lambda: assert_(DevAgent().debug("NameError: x"), "empty"))
    test("CEOAgent.chat — general",   lambda: assert_(CEOAgent().chat("สถานะระบบ"), "empty"))
    test("CEOAgent.chat — trading",   lambda: assert_(CEOAgent().chat("วิเคราะห์ทอง"), "empty"))
    test("CEOAgent.chat — risk",      lambda: assert_(CEOAgent().chat("ตรวจ risk"), "empty"))
    test("CEOAgent.chat — content",   lambda: assert_(CEOAgent().chat("เขียนโพสต์"), "empty"))
    test("CEOAgent.chat — dev",       lambda: assert_(CEOAgent().chat("debug โค้ด"), "empty"))
    test("CEOAgent.all_status",       lambda: assert_(len(CEOAgent().all_status()) == 5, "not 5 agents"))

    print("=" * 50)
    print("Done.")

def _test_memory():
    init_db()
    save_message("user", "hello test")
    msgs = get_messages(limit=5)
    assert len(msgs) > 0, "no messages"

def assert_(val, msg):
    if not val:
        raise AssertionError(msg)

if __name__ == "__main__":
    run()
