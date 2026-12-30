"""Dual-channel client for the pandaData online test / authorized endpoints.

- With PANDA_PHONE + PANDA_NID: call the full-data HTTP endpoint.
- Without credentials (or when the full call fails): call the docs site's
  online test endpoint, which returns a truncated section.

No SDK dependency is required; everything uses the standard library.
"""
from __future__ import annotations

import json
import os
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

TEST_BASE = os.getenv("PANDA_TEST_BASE", "http://120.26.45.202:8100").rstrip("/")
FULL_BASE = os.getenv("PANDA_FULL_BASE", "http://120.26.45.202:8200").rstrip("/")
TIMEOUT = float(os.getenv("PANDA_TIMEOUT", "30"))

NOTICE = (
    "当前返回的是在线测试的截断数据，仅含前 10 条，不代表全量。"
    "学习交流可联系微信：pandastock888 / onestock188（QQ：2727517694）"
)


def _get(url: str) -> dict[str, Any]:
    req = Request(url, headers={"User-Agent": "pandastock-online-mcp/1.0"})
    with urlopen(req, timeout=TIMEOUT) as resp:
        return json.loads(resp.read().decode("utf8"))


def _query(fn: str, params: dict[str, Any], *, phone: str | None = None,
           nid: str | None = None) -> str:
    clean = {k: v for k, v in params.items() if v is not None and v != ""}
    if phone:
        clean["phone"] = phone
    if nid:
        clean["nid"] = nid
    return urlencode(clean, doseq=True)


def call_test(fn: str, params: dict[str, Any]) -> dict[str, Any]:
    """Call the docs-site test endpoint (truncated section)."""
    url = f"{TEST_BASE}/api/call?function={fn}&{_query(fn, params)}"
    try:
        payload = _get(url)
    except (HTTPError, URLError, TimeoutError, OSError) as exc:
        return {"ok": False, "error": f"test endpoint unavailable: {exc}"}
    data = payload.get("data")
    meta = {
        "total": payload.get("total"),
        "returned": payload.get("returned"),
        "truncated": bool(payload.get("truncated")),
    }
    return {"ok": bool(payload.get("ok")), "data": data, "meta": meta}


def call_full(fn: str, params: dict[str, Any], phone: str, nid: str) -> dict[str, Any]:
    """Call the authorized HTTP endpoint for full data."""
    url = f"{FULL_BASE}/api/{fn}?{_query(fn, params, phone=phone, nid=nid)}"
    try:
        payload = _get(url)
    except (HTTPError, URLError, TimeoutError, OSError) as exc:
        return {"ok": False, "error": f"full endpoint unavailable: {exc}"}
    data = payload.get("data")
    if not payload.get("ok") or payload.get("empty") or not data:
        return {"ok": False, "error": "full endpoint returned no data for these credentials"}
    return {"ok": True, "data": data}


def call(fn: str, params: dict[str, Any], phone: str | None = None,
         nid: str | None = None) -> dict[str, Any]:
    """Prefer full data when credentials exist; fall back to the test endpoint."""
    warnings: list[str] = []
    if phone and nid:
        full = call_full(fn, params, phone, nid)
        if full.get("ok"):
            return {"ok": True, "mode": "full", "data": full["data"]}
        warnings.append(full.get("error", "full call failed"))

    section = call_test(fn, params)
    result: dict[str, Any] = {
        "ok": section.get("ok", False),
        "mode": "section",
        "notice": NOTICE,
        "meta": section.get("meta", {}),
        "data": section.get("data"),
    }
    if section.get("error"):
        result["error"] = section["error"]
    if warnings:
        result["warnings"] = warnings
    return result


def call_with_env(fn: str, params: dict[str, Any]) -> dict[str, Any]:
    return call(fn, params, os.getenv("PANDA_PHONE"), os.getenv("PANDA_NID"))