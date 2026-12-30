"""pandaData online-test MCP server (stdio).

Exposes the request-type interfaces that the docs site can test. When the
operator sets PANDA_PHONE / PANDA_NID the server calls the authorized HTTP
endpoint for full data; otherwise it calls the docs site's online test
endpoint and reports that the result is a truncated section.

Run:
    python -m panda_online_mcp.server

Config (environment):
    PANDA_PHONE / PANDA_NID      authorized credentials (optional)
    PANDA_TEST_BASE              default http://120.26.45.202:8100
    PANDA_FULL_BASE              default http://120.26.45.202:8200
    PANDA_TIMEOUT                default 30 seconds
"""
from __future__ import annotations

import asyncio
import json
import os
from pathlib import Path
from typing import Any

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import TextContent, Tool

from . import client

HERE = Path(__file__).resolve().parent
TOOLS = json.loads((HERE / "tools_data.json").read_text(encoding="utf8"))
BY_NAME = {t["name"]: t for t in TOOLS}

server = Server("panda-data-online", version="0.1.0")

DESCRIPTION_NOTE = (
    " 在线测试返回截断数据（通常前 10 条）；配置 PANDA_PHONE/PANDA_NID 后返回全量。"
)


def _schema(meta: dict) -> dict[str, Any]:
    props = {}
    required = []
    for p in meta["params"]:
        prop: dict[str, Any] = {
            "type": {"string": "string", "number": "number", "integer": "integer",
                     "boolean": "boolean", "array": "array"}.get(p["type"], "string"),
            "description": p.get("desc") or "",
        }
        if "example" in p:
            prop["default"] = p["example"]
        props[p["name"]] = prop
        if p.get("required"):
            required.append(p["name"])
    return {"type": "object", "properties": props, "required": required}


@server.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name=meta["name"],
            title=meta["title"],
            description=(meta["description"] + DESCRIPTION_NOTE).strip(),
            inputSchema=_schema(meta),
        )
        for meta in TOOLS
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict[str, Any]) -> list[TextContent]:
    meta = BY_NAME.get(name)
    if meta is None:
        return [TextContent(type="text", text=json.dumps(
            {"ok": False, "error": f"unknown tool: {name}"}, ensure_ascii=False))]

    params = {k: v for k, v in (arguments or {}).items() if k in {p["name"] for p in meta["params"]}}
    missing = [p["name"] for p in meta["params"] if p.get("required") and p["name"] not in params]
    if missing:
        return [TextContent(type="text", text=json.dumps(
            {"ok": False, "error": "missing required parameters", "missing": missing},
            ensure_ascii=False))]

    result = client.call_with_env(name, params)
    return [TextContent(type="text", text=json.dumps(result, ensure_ascii=False, default=str))]


async def _run() -> None:
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


def main() -> None:
    asyncio.run(_run())


def selftest() -> None:
    """Call a few tools directly, without MCP, to check connectivity."""
    os.environ.pop("PANDA_PHONE", None)
    os.environ.pop("PANDA_NID", None)
    checks = [
        ("get_ch_one_stock_real", {"code": "600519"}),
        ("get_ch_stock_front_day_history", {"code": "600519"}),
        ("get_lhb_data", {"date": "20261120"}),
    ]
    for fn, params in checks:
        result = client.call_with_env(fn, params)
        mode = result.get("mode")
        total = (result.get("meta") or {}).get("total")
        print(f"{fn}: ok={result.get('ok')} mode={mode} total={total}")
    print("selftest done")


if __name__ == "__main__":
    main()