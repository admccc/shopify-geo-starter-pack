# Shopify GEO Starter Pack — ChatGPT Shopping & Perplexity Visibility Templates

Drop-in Shopify Liquid templates, `/llms.txt` manifest, `robots.txt.liquid` AI-crawler rules, and a zero-dependency 12-point GEO audit CLI to make your Shopify or DTC store readable by **ChatGPT Shopping (`OAI-SearchBot` / `GPTBot`)**, **Perplexity (`PerplexityBot`)**, **Claude (`ClaudeBot`)**, and **Google Gemini**.

- **Free 12-Point ChatGPT Shopping Checker:** https://geo.jzcsz.top/chatgpt-shopping-checker
- **Free Shopify `llms.txt` Generator + 1-Click ZIP:** https://geo.jzcsz.top/shopify-llms-txt-generator
- **Free Shopify FAQ & Product Schema Builder:** https://geo.jzcsz.top/shopify-faq-schema-builder
- **Full GEO Workspace & VS Competitor Battlecard:** https://geo.jzcsz.top/app

---

## What's Inside

| File | Purpose |
|---|---|
| [`templates/robots.txt.liquid`](./templates/robots.txt.liquid) | Preserves Shopify default rules while explicitly allowing `GPTBot`, `OAI-SearchBot`, `PerplexityBot`, `ClaudeBot`, and `Google-Extended`. |
| [`snippets/geoshop-jsonld.liquid`](./snippets/geoshop-jsonld.liquid) | Dynamic Shopify Liquid snippet outputting valid Schema.org `Product` + `Offer` + `FAQPage` JSON-LD. |
| [`llms.txt`](./llms.txt) | Clean markdown catalog manifest for LLM retrieval agents. |
| [`INSTALL-SHOPIFY.md`](./INSTALL-SHOPIFY.md) | 3-step installation checklist for Shopify themes. |
| [`scripts/audit_store.py`](./scripts/audit_store.py) | Zero-dependency Python CLI to score any live storefront URL (`0–100`). |

## Quick Audit From Your Terminal

```bash
python3 scripts/audit_store.py https://yourstore.com/products/hero-sku
```

Or run a visual audit with **AI Shopping Card Preview**, **Side-by-Side Competitor Comparison**, and **White-Label Agency PDF Export** at **[geo.jzcsz.top/app](https://geo.jzcsz.top/app)** (no signup required).

## Related Free E-Commerce Tools

- **ListingShield (Amazon, TikTok Shop & EU GPSR Compliance Checker):** https://shield.jzcsz.top
- **CommerceSuite Hub:** https://suite.jzcsz.top

## License

MIT — see [LICENSE](./LICENSE).
