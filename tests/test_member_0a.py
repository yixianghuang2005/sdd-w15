from config import MAX_INPUT_CHARS
from ai_client import make_fake_ask
from service import make_cards

def test_blank_notes():
    result = make_cards("   ", "基礎", make_fake_ask("Q: q\nA: a"))
    assert result["ok"] is False

def test_notes_too_long():
    result = make_cards("字" * (MAX_INPUT_CHARS + 1),
                        "基礎", make_fake_ask("Q: q\nA: a"))
    assert result["ok"] is False
    assert "筆記太長" in result["message"]