from service import parse_cards, make_cards
from ai_client import make_fake_ask

REPLY = "Q: 測試一\nA: 答案一\n\nQ: 測試二\nA: 答案二"


def test_parse_two_cards():
    cards = parse_cards(REPLY)
    assert len(cards) == 3  # 第一個 commit 故意寫錯
    assert cards[0]["q"] == "測試一"


def test_success_message():
    result = make_cards("測試筆記", "基礎", make_fake_ask(REPLY))
    assert result["ok"] is True
    assert result["message"] == "已產生 2 張卡片。"