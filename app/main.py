from fastapi import FastAPI

from app.models import ContentReviewResponse, ProductInput
from app.services.content_agent import ContentAgent

app = FastAPI(title="跨境电商智能 Agent", version="0.1.0")
agent = ContentAgent()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "cross-border-ecommerce-agent"}


@app.post("/api/v1/products/content-review", response_model=ContentReviewResponse)
def content_review(product: ProductInput) -> ContentReviewResponse:
    return agent.run(product)
