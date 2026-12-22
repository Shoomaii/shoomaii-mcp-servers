# Company Dossier & Signals API MCP Server (`io.github.Shoomaii/company-dossier`)

Assemble a complete company intelligence dossier in `<3s` per domain: site summary & pricing/careers/docs links, Cloudflare DoH MX/SPF/DMARC security grade, tech stack, Trust Center vendor, `llms.txt`, live ATS headcount, and GitHub organization pulse — runs on Apify.

- **Streamable HTTP Endpoint (Apify's MCP server; direct Standby endpoint paused):** `https://mcp.apify.com/?tools=shoomaii/company-dossier`
- **MCP Tool:** `shoomaii--company-dossier` (runs the Actor as a batch run with its normal input)
- **Apify Store:** https://apify.com/shoomaii/company-dossier

## Client Config

```json
{
  "mcpServers": {
    "company-dossier": {
      "type": "streamable-http",
      "url": "https://mcp.apify.com/?tools=shoomaii/company-dossier",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```
