# B2B SaaS Pricing Extractor & Change Monitor MCP Server (`io.github.Shoomaii/saas-pricing-monitor`)

Auto-discover SaaS `/pricing` pages and deterministically extract structured plan tiers (monthly/annual price, seat vs. usage billing, free tier, free trial, Contact Sales, and Enterprise SSO paywall) — runs on Apify.

- **Streamable HTTP Endpoint (Apify's MCP server; direct Standby endpoint paused):** `https://mcp.apify.com/?tools=shoomaii/saas-pricing-monitor`
- **MCP Tool:** `shoomaii--saas-pricing-monitor` (runs the Actor as a batch run with its normal input)
- **Apify Store:** https://apify.com/shoomaii/saas-pricing-monitor

## Client Config

```json
{
  "mcpServers": {
    "saas-pricing-monitor": {
      "type": "streamable-http",
      "url": "https://mcp.apify.com/?tools=shoomaii/saas-pricing-monitor",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```
