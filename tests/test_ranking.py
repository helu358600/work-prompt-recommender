import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "scripts"))
from recommend import recommend


def test_ranking_returns_top3():
    result = recommend("Need prospecting email for pipeline expansion", top_k=3)
    assert len(result["recommendations"]) == 3


def test_sales_rank_top_is_sales_or_general():
    result = recommend("Need prospect outreach and objection handling plan", top_k=3)
    assert result["recommendations"][0]["role"] in ["sales", "any-role"]
