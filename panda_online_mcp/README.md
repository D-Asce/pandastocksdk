# panda_online_mcp · 在线数据学习 MCP

把 pandaData 文档站上可在线测试的请求类接口，暴露成 MCP 工具，供 Claude、Cursor 等客户端直接调用，用于**学习交流**。

- **201 个工具**：按文档站有「测试」按钮的请求类接口生成
- **两种模式**：配置了 `PANDA_PHONE` / `PANDA_NID` 就取全量数据；没有配置就用在线测试端点返回数据截面
- 返回里会明确标注 `mode`（`full` / `section`）和是否截断

## 运行

需要 Python 3.9+ 与 `mcp` 包。

```bash
# 在仓库根目录执行
python -m panda_online_mcp.server
```

自检（不启动 MCP，直接调几个接口看连通性）：

```bash
python -c "from panda_online_mcp.server import selftest; selftest()"
```

## 客户端配置

Claude Desktop / Cursor 的 `mcpServers` 配置：

```json
{
  "mcpServers": {
    "panda-online": {
      "command": "python",
      "args": ["-m", "panda_online_mcp.server"],
      "cwd": "D:/code/net/pandastocksdk"
    }
  }
}
```

把 `cwd` 换成你自己的仓库路径。

## 两种返回模式

**没有配置凭证（在线测试）**

```json
{
  "ok": true,
  "mode": "section",
  "notice": "当前返回的是在线测试的截断数据，仅含前 10 条，不代表全量。学习交流可联系微信：pandastock888 / onestock188（QQ：2727517694）",
  "meta": { "total": 5617, "returned": 10, "truncated": true },
  "data": { "...": "..." }
}
```

**配置了 PANDA_PHONE / PANDA_NID（全量）**

```json
{ "ok": true, "mode": "full", "data": { "...": "..." } }
```

## 环境变量

| 变量 | 说明 |
|---|---|
| `PANDA_PHONE` / `PANDA_NID` | 自己的授权凭证；不填则用在线测试端点 |
| `PANDA_TEST_BASE` | 在线测试端点，默认 `http://120.26.45.202:8100` |
| `PANDA_FULL_BASE` | 全量端点，默认 `http://120.26.45.202:8200` |
| `PANDA_TIMEOUT` | 超时秒数，默认 30 |

## 说明

- 在线测试端点返回的是数据截面，可能只有部分记录或时间范围，不代表全量数据
- 订阅推送、回放注册类接口不提供工具，测试端点也不支持
- 列表里的 201 个工具由 `tools_data.json` 定义，可用 `python -m panda_online_mcp.gen_tools` 重新生成
- 学习交流：微信 `pandastock888` / `onestock188`（QQ `2727517694`）

*数据仅用于学习研究，请遵守数据提供方条款与相关法律法规，不构成任何投资建议。*