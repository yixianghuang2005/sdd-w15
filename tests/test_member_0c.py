from ai_client import make_fake_ask
from service import make_cards


def test_fake_ai_returns_configured_reply():
    ask = make_fake_ask("Q: 問題\nA: 答案")
    assert ask("任何指令") == "Q: 問題\nA: 答案"


def test_ai_unavailable():
    def broken_ask(prompt):
        raise RuntimeError("network")

    result = make_cards("筆記", "基礎", broken_ask)
    assert result["ok"] is False
    assert result["message"] == "AI 暫時無法回應，請稍後再試。"
