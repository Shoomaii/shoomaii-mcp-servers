# Podcast & Newsletter Sponsor Intelligence MCP Server (`io.github.Shoomaii/podcast-newsletter-sponsors`)

Pass podcast show names, Apple Podcasts links, RSS feeds, or Substack/Beehiiv newsletters to extract active brand sponsors, promo codes, vanity/UTM links, placement dates, and repeat-sponsor counts.

- **Streamable HTTP Endpoint (Apify's MCP server; direct Standby endpoint paused):** `https://mcp.apify.com/?tools=shoomaii/podcast-newsletter-sponsor-intel`
- **MCP Tool:** `shoomaii--podcast-newsletter-sponsor-intel` (runs the Actor as a batch run with its normal input)
- **Apify Store:** https://apify.com/shoomaii/podcast-newsletter-sponsor-intel

## Client Config

```json
{
  "mcpServers": {
    "podcast-newsletter-sponsors": {
      "type": "streamable-http",
      "url": "https://mcp.apify.com/?tools=shoomaii/podcast-newsletter-sponsor-intel",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```
