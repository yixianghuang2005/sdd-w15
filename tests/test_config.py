from config import LEVELS, CARD_COUNT, MAX_INPUT_CHARS

def test_config():
    assert "基礎" in LEVELS
    assert "進階" in LEVELS
    assert CARD_COUNT == 3
    assert MAX_INPUT_CHARS == 1000