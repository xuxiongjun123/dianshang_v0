from typing import Literal

from pydantic import BaseModel, Field


Platform = Literal["amazon", "shopify", "tiktok_shop", "independent_site"]
Market = Literal["US", "JP", "KR", "SG"]


class ProductInput(BaseModel):
    product_name: str = Field(min_length=1, max_length=120)
    category: str = Field(min_length=1, max_length=80)
    features: list[str] = Field(default_factory=list, max_length=20)
    target_market: Market
    platform: Platform
    price: float | None = Field(default=None, ge=0)
    materials: str | None = Field(default=None, max_length=300)
    usage: str | None = Field(default=None, max_length=500)
    restrictions: list[str] = Field(default_factory=list, max_length=20)


class GeneratedContent(BaseModel):
    language: str
    title: str
    selling_points: list[str]
    description: str
    tags: list[str]


class ComplianceIssue(BaseModel):
    rule_id: str
    severity: Literal["low", "medium", "high"]
    field: str
    message: str
    suggestion: str


class ReviewResult(BaseModel):
    passed: bool
    risk_level: Literal["low", "medium", "high"]
    issues: list[ComplianceIssue]


class ContentReviewResponse(BaseModel):
    content: GeneratedContent
    compliance: ReviewResult
