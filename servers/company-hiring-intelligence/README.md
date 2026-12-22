# Company Hiring Intelligence & Tech Stack MCP Server (`io.github.Shoomaii/company-hiring-intelligence`)

Auto-discovers any company's ATS board from its domain and returns open role counts, Engineering / GTM / AI mix, seniority distribution, USD salary medians, and 80+ internal tech tools mined from live job descriptions.

- **Streamable HTTP Endpoint (Apify's MCP server; direct Standby endpoint paused):** `https://mcp.apify.com/?tools=shoomaii/company-hiring-intelligence`
- **MCP Tool:** `shoomaii--company-hiring-intelligence` (runs the Actor as a batch run with its normal input)
- **Apify Store:** https://apify.com/shoomaii/company-hiring-intelligence

## Client Config

```json
{
  "mcpServers": {
    "company-hiring-intelligence": {
      "type": "streamable-http",
      "url": "https://mcp.apify.com/?tools=shoomaii/company-hiring-intelligence",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```
