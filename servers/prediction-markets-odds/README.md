# Prediction Markets Odds MCP Server (`io.github.Shoomaii/prediction-markets-odds`)

Live normalized probabilities, bid/ask spreads, 24h USD volume, and close dates across **Polymarket and Kalshi** — runs on Apify.

- **Streamable HTTP Endpoint (Apify's MCP server; direct Standby endpoint paused):** `https://mcp.apify.com/?tools=shoomaii/prediction-markets-odds`
- **MCP Tool:** `shoomaii--prediction-markets-odds` (runs the Actor as a batch run with its normal input)
- **Apify Store:** https://apify.com/shoomaii/prediction-markets-odds

## Client Config

```json
{
  "mcpServers": {
    "prediction-markets-odds": {
      "type": "streamable-http",
      "url": "https://mcp.apify.com/?tools=shoomaii/prediction-markets-odds",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```
