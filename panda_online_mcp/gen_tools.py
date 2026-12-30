"""Regenerate tools_data.json from the docs site's apis.json.

Usage:
    python -m panda_online_mcp.gen_tools
"""
from __future__ import annotations

import json
from pathlib import Path
from urllib.request import Request, urlopen

SITE = "http://120.26.45.202/apis.json"
OUT = Path(__file__).resolve().parent / "tools_data.json"

NO_TEST = {
    "ch_sub_trans_ex", "ch_sub_order_ex", "ch_sub_auction_ex",
    "ch_stock_sub_thousand_level", "replay_ch_stock_tran",
    "replay_ch_stock_order", "replay_ch_stock_auction",
}

EXAMPLES = {
    "code": "600519",
    "date": "20261120",
    "day": "2026-11-20",
    "minute": "5",
}


def main() -> None:
    req = Request(SITE, headers={"User-Agent": "pandastock-online-mcp/1.0"})
    with urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf8"))

    seen: dict[str, dict] = {}
    for cat in data["categories"]:
        for api in cat["apis"]:
            fn = api["function"]
            if api["kind"] != "request" or fn in NO_TEST or fn in seen:
                continue
            params = []
            example = {}
            for p in api.get("params") or []:
                item = {
                    "name": p["name"],
                    "type": p.get("type", "string"),
                    "required": bool(p.get("required")),
                    "desc": p.get("desc", ""),
                }
                sample = p.get("default")
                if sample in (None, ""):
                    sample = EXAMPLES.get(p["name"], "")
                if sample not in (None, ""):
                    item["example"] = sample
                    example[p["name"]] = sample
                params.append(item)
            seen[fn] = {
                "name": fn,
                "title": api["name"],
                "description": ((api.get("brief") or "") + " " + (api.get("description") or "")).strip(),
                "category": cat["name"],
                "params": params,
                "example": example,
            }

    OUT.write_text(json.dumps(list(seen.values()), ensure_ascii=False, indent=1), encoding="utf8")
    print("tools:", len(seen), "->", OUT)


if __name__ == "__main__":
    main()