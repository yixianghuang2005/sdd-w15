from service import make_cards
from ai_client import make_fake_ask


def test_invalid_level():
    result = make_cards("筆記", "__invalid__", make_fake_ask("Q: q\nA: a"))
    assert result["ok"] is False  # 故意錯
    assert result["message"] == "請選擇難度。"


def test_wrong_ai_format():
    result = make_cards("筆記", "進階", make_fake_ask("格式不正確"))
    assert result["ok"] is False
    assert result["message"] == "AI 回覆格式不正確，請再試一次。"