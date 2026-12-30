import re

from app.models import ComplianceIssue, GeneratedContent, ProductInput, ReviewResult


MARKET_LANGUAGES = {"US": "English", "JP": "Japanese", "KR": "Korean", "SG": "English"}
ABSOLUTE_WORDS = ["最好的", "第一", "最好", "best", "number one", "最高", "100%", "guaranteed"]
MEDICAL_WORDS = ["治疗", "治愈", "预防疾病", "cure", "treat", "prevent disease"]


def review(product: ProductInput, content: GeneratedContent) -> ReviewResult:
    issues: list[ComplianceIssue] = []
    text = " ".join([content.title, *content.selling_points, content.description]).lower()

    for word in ABSOLUTE_WORDS:
        if word.lower() in text:
            issues.append(ComplianceIssue(
                rule_id="ABSOLUTE_CLAIM", severity="high", field="content",
                message=f"包含未经证明的绝对化表述：{word}", suggestion="改为客观、可验证的功能描述。"
            ))
    for word in MEDICAL_WORDS:
        if word.lower() in text:
            issues.append(ComplianceIssue(
                rule_id="MEDICAL_CLAIM", severity="high", field="content",
                message=f"可能涉及医疗功效宣称：{word}", suggestion="删除医疗功效承诺，补充适用范围和证据。"
            ))
    if not product.features:
        issues.append(ComplianceIssue(
            rule_id="MISSING_FEATURES", severity="medium", field="features",
            message="缺少商品核心特征，内容可信度不足。", suggestion="补充 2-5 个可验证的产品特征。"
        ))
    if not product.usage:
        issues.append(ComplianceIssue(
            rule_id="MISSING_USAGE", severity="low", field="usage",
            message="缺少使用场景。", suggestion="补充目标用户和典型使用场景。"
        ))
    if re.search(r"夸大|永久|零风险", text):
        issues.append(ComplianceIssue(
            rule_id="SENSITIVE_MARKETING", severity="medium", field="content",
            message="包含高风险营销词。", suggestion="改为中性、可验证的表述。"
        ))

    risk = "high" if any(i.severity == "high" for i in issues) else "medium" if issues else "low"
    return ReviewResult(passed=not issues, risk_level=risk, issues=issues)
