from app.models import ContentReviewResponse, GeneratedContent, ProductInput
from app.services.compliance import MARKET_LANGUAGES, review
from app.services.llm import LLMClient


class ContentAgent:
    def __init__(self, llm: LLMClient | None = None) -> None:
        self.llm = llm or LLMClient()

    def run(self, product: ProductInput) -> ContentReviewResponse:
        raw = self.llm.generate(
            f"为{product.product_name}生成{product.target_market}商品内容",
            language=MARKET_LANGUAGES[product.target_market],
            product=product.model_dump(),
        )
        content = GeneratedContent.model_validate(raw)
        return ContentReviewResponse(content=content, compliance=review(product, content))
