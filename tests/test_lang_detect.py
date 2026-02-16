import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "scripts"))
from recommend import detect_language


def test_detect_zh():
    assert detect_language("请帮我写一个项目复盘") == "zh"


def test_detect_en():
    assert detect_language("Please summarize this project update") == "en"
