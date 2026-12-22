# Prediction Markets Arbitrage & L2 Slippage MCP Server (`io.github.Shoomaii/prediction-markets-arb`)

Cross-venue **Polymarket and Kalshi** arbitrage scanner and L2 orderbook slippage API. Walks live CLOB and Kalshi books, computes fee-adjusted net arb % and executable VWAP at $100 / $1,000 / $10,000, and flags UMA vs. CFTC resolution risk.

- **Streamable HTTP Endpoint (Apify's MCP server; direct Standby endpoint paused):** `https://mcp.apify.com/?tools=shoomaii/prediction-markets-arb`
- **MCP Tool:** `shoomaii--prediction-markets-arb` (runs the Actor as a batch run with its normal input)
- **Apify Store:** https://apify.com/shoomaii/prediction-markets-arb

## Client Config

```json
{
  "mcpServers": {
    "prediction-markets-arb": {
      "type": "streamable-http",
      "url": "https://mcp.apify.com/?tools=shoomaii/prediction-markets-arb",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```
