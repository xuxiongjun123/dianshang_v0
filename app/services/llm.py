import os
from typing import Any


class LLMClient:
    """可替换模型适配层。第一阶段默认 mock，保证离线可运行。"""

    def __init__(self) -> None:
        self.provider = os.getenv("LLM_PROVIDER", "mock")

    def generate(self, prompt: str, *, language: str, product: dict[str, Any]) -> dict[str, Any]:
        if self.provider != "mock":
            raise RuntimeError(
                "当前仅内置 mock provider，请在下一阶段实现 OpenAI-compatible 中国大模型适配。"
            )
        name = product["product_name"]
        features = product.get("features") or ["实用设计", "便于日常使用"]
        title = f"{name} | {features[0]} | 日常使用款"
        points = [f"{feature}，满足日常使用需求" for feature in features[:5]]
        description = (
            f"{name}适合日常生活场景使用。产品重点是{ '、'.join(features[:3]) }。"
            "请在使用前阅读说明，并根据实际需求选择。"
        )
        tags = [name, product["category"], "日常用品"]
        return {
            "language": language,
            "title": title,
            "selling_points": points,
            "description": description,
            "tags": tags,
        }
