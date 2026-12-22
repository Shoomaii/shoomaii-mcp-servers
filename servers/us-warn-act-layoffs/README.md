# US WARN Act Layoff Tracker MCP Server (`io.github.Shoomaii/us-warn-act-layoffs`)

Query official US state WARN Act mass-layoff and facility closure filings across **CA, NY, WA, MD, OR, WI, and IN** in one normalized schema with public stock ticker & domain mapping — runs on Apify.

- **Streamable HTTP Endpoint (Apify's MCP server; direct Standby endpoint paused):** `https://mcp.apify.com/?tools=shoomaii/us-warn-act-layoffs`
- **MCP Tool:** `shoomaii--us-warn-act-layoffs` (runs the Actor as a batch run with its normal input)
- **Apify Store:** https://apify.com/shoomaii/us-warn-act-layoffs

## Client Config

```json
{
  "mcpServers": {
    "us-warn-act-layoffs": {
      "type": "streamable-http",
      "url": "https://mcp.apify.com/?tools=shoomaii/us-warn-act-layoffs",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```
