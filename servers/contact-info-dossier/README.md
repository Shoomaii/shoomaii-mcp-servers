# Website Contact Details, Email & Company Dossier MCP Server (`io.github.Shoomaii/contact-info-dossier`)

Turn a list of company websites into contact records: emails, phone numbers, social profiles (LinkedIn, X, Instagram, Facebook, YouTube, GitHub), mail setup (MX, SPF, DMARC), tech stack, and contact, pricing and careers links. Plain HTTP only, with no browser or proxies.

- **Streamable HTTP Endpoint:** `https://shoomaii--contact-info-dossier.apify.actor/mcp`
- **MCP Tool:** `extract_website_contacts_and_dossier`
- **Apify Store:** https://apify.com/shoomaii/contact-info-dossier
- **Price:** $0.002 per domain ($2 per 1,000), however many pages are read (Apify pay-per-event)

## Client Config

```json
{
  "mcpServers": {
    "contact-info-dossier": {
      "type": "streamable-http",
      "url": "https://shoomaii--contact-info-dossier.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```
