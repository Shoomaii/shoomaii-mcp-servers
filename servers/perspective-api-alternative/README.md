# Perspective API Alternative MCP Server (`io.github.Shoomaii/perspective-api-alternative`)

Score comments for toxicity with the same attributes and response shape as Google's Perspective API, which shuts down on December 31, 2026. Seven attributes come from a multilingual model; the rest of Perspective's attributes are approximate English-only scores and are flagged as such. Comment text is never logged.

- **Streamable HTTP Endpoint:** `https://shoomaii--perspective-api-alternative.apify.actor/mcp`
- **MCP Tool:** `analyze_comments_toxicity`
- **Apify Store:** https://apify.com/shoomaii/perspective-api-alternative
- **Price:** $0.25 per 1,000 scored comments (Apify pay-per-event)

## Client Config

```json
{
  "mcpServers": {
    "perspective-api-alternative": {
      "type": "streamable-http",
      "url": "https://shoomaii--perspective-api-alternative.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

The same Actor also serves the Perspective-style `/v1alpha1/comments:analyze` endpoint and an OpenAI-style `/v1/moderations` endpoint; see the Apify Store page for both.
