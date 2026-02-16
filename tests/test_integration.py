import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "scripts"))
from recommend import recommend


def test_integration_shape():
    result = recommend("帮我写一份故障复盘 RCA", top_k=3)
    assert "detected_role" in result
    assert "detected_language" in result
    assert "recommendations" in result
    assert len(result["recommendations"]) == 3
    for item in result["recommendations"]:
        assert "prompt_en" in item
        assert "prompt_zh" in item
        assert "use_en" in item
        assert "use_zh" in item
        assert "example_en" in item
        assert "example_zh" in item
