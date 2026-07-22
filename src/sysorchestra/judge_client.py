"""LLM-as-Judge 客户端占位：仅通过环境变量读密钥，不落盘。"""
from __future__ import annotations

import os
from typing import Any


def judge_available() -> bool:
    return bool(os.environ.get("OPENAI_API_KEY"))


def call_judge(prompt: str, model: str | None = None) -> str:
    """
    调用兼容 OpenAI Chat Completions 的评测端点。
    需设置 OPENAI_API_KEY；可选 OPENAI_BASE_URL。
    未配置时抛出 RuntimeError（避免静默假评分）。
    """
    if not judge_available():
        raise RuntimeError("未设置 OPENAI_API_KEY，无法调用 judge")

    try:
        from openai import OpenAI
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError("需要 openai 包：pip install openai") from exc

    client_kwargs: dict[str, Any] = {"api_key": os.environ["OPENAI_API_KEY"]}
    base = os.environ.get("OPENAI_BASE_URL")
    if base:
        client_kwargs["base_url"] = base

    client = OpenAI(**client_kwargs)
    use_model = model or os.environ.get("SYSORCHESTRA_JUDGE_MODEL", "gpt-5.5")
    resp = client.chat.completions.create(
        model=use_model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    return (resp.choices[0].message.content or "").strip()
