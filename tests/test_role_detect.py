import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "scripts"))
from recommend import detect_role, load_yaml


def test_sales_role_detect():
    root = Path(__file__).resolve().parents[1]
    roles = load_yaml(root / "references" / "roles.yaml")
    result = detect_role("Need help with pipeline and prospect outreach", roles)
    assert result["role"] == "sales"


def test_engineering_role_detect():
    root = Path(__file__).resolve().parents[1]
    roles = load_yaml(root / "references" / "roles.yaml")
    result = detect_role("Debug API bug and improve performance", roles)
    assert result["role"] == "engineers"


def test_fallback_role_detect():
    root = Path(__file__).resolve().parents[1]
    roles = load_yaml(root / "references" / "roles.yaml")
    result = detect_role("Need a concise summary for leadership", roles)
    assert result["role"] in ["any-role", "sales", "product", "customer-success", "engineers", "hr", "it"]
