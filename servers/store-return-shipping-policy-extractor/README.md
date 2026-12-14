# Store Return & Shipping Policy Extractor MCP Server (`io.github.Shoomaii/store-return-shipping-policy-extractor`)

Give it store domains and it reads each store's return, refund and shipping pages, then returns the terms as fields: whether returns are accepted, the return window and when it starts, exchanges, who pays return shipping and any fee, restocking fee, refund method, refund days, item conditions, free-shipping threshold, delivery days and international shipping. Each term comes with the sentence it was read from and the page URL. Works on Shopify, WooCommerce, BigCommerce, Wix, Squarespace and custom stores. Plain HTTP; some large stores refuse cloud requests, and those rows are free.

- **Streamable HTTP Endpoint:** `https://shoomaii--store-return-shipping-policy-extractor.apify.actor/mcp`
- **MCP Tool:** `get_store_policies`
- **Apify Store:** https://apify.com/shoomaii/store-return-shipping-policy-extractor
- **Price:** $0.006 per store whose terms were read ($6 per 1,000); unreachable stores and stores with no readable policy are free (Apify pay-per-event)

## Client Config

```json
{
  "mcpServers": {
    "store-return-shipping-policy-extractor": {
      "type": "streamable-http",
      "url": "https://shoomaii--store-return-shipping-policy-extractor.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```
