# 跨境电商智能 Agent

第一阶段 MVP 面向商品内容生成与合规审核，支持 Amazon、Shopify、TikTok Shop 和独立站的基础内容模板，覆盖美国、日本、韩国、新加坡市场。

## 快速开始

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

打开 http://127.0.0.1:8000/docs 查看 API 文档。

## 当前能力

- 根据商品信息生成标题、卖点、描述和标签
- 按市场语言输出中文、英语、日语、韩语
- 基于内置规则做敏感词、绝对化宣传、医疗功效和缺失字段审核
- 返回风险等级、问题清单和修改建议
- 通过 `LLM_PROVIDER=mock|openai_compatible` 预留中国大模型接入点

## 示例

```powershell
Invoke-RestMethod -Uri http://127.0.0.1:8000/api/v1/products/content-review `
  -Method Post -ContentType 'application/json' -Body (@{
    product_name='便携榨汁杯'
    category='厨房电器'
    features=@('304不锈钢刀头','USB-C充电','便携设计')
    target_market='US'
    platform='amazon'
    price=29.99
  } | ConvertTo-Json)
```

## 目录

```text
app/
  main.py                 FastAPI 入口
  models.py               请求与响应模型
  services/content_agent.py 内容生成与审核编排
  services/compliance.py 规则审核
  services/llm.py         模型适配层
tests/                    自动化测试
```
