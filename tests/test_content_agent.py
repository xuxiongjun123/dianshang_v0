from app.main import content_review, health
from app.models import ProductInput


def test_health():
    assert health()["status"] == "ok"


def test_content_review_returns_content_and_passes_basic_product():
    result = content_review(ProductInput.model_validate({
        "product_name": "Portable Blender",
        "category": "Kitchen Appliance",
        "features": ["USB-C charging", "304 stainless steel blade"],
        "target_market": "US",
        "platform": "amazon",
        "usage": "home and travel",
    }))
    assert result.content.language == "English"
    assert result.content.title
    assert result.compliance.passed is True


def test_missing_features_is_flagged():
    result = content_review(ProductInput.model_validate({
        "product_name": "Sample Product",
        "category": "Home",
        "target_market": "JP",
        "platform": "shopify",
    }))
    rule_ids = {issue.rule_id for issue in result.compliance.issues}
    assert "MISSING_FEATURES" in rule_ids
