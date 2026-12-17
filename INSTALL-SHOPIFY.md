# 3-Step Shopify AI Search (GEO) Installation Guide

1. **Unblock AI Shopping Crawlers (`templates/robots.txt.liquid`)**
   - In Shopify Admin, go to **Online Store -> Themes -> ... -> Edit code**.
   - Under `templates/`, create or edit `robots.txt.liquid` and paste `templates/robots.txt.liquid` from this repo.
   - This preserves Shopify's default rules while explicitly allowing `GPTBot`, `OAI-SearchBot`, `PerplexityBot`, `ClaudeBot`, and `Google-Extended`.

2. **Add Product + FAQPage Structured Data (`snippets/geoshop-jsonld.liquid`)**
   - Under `snippets/`, click **Add a new snippet** named `geoshop-jsonld.liquid` and paste `snippets/geoshop-jsonld.liquid`.
   - Open `layout/theme.liquid` and add `{% render 'geoshop-jsonld' %}` right before `</head>`.

3. **Publish `/llms.txt`**
   - Customize `llms.txt` with your brand's flagship products and factual buyer FAQs (or generate one automatically at https://geo.berylkit.com/shopify-llms-txt-generator).
   - Serve it at `https://yourstore.com/llms.txt` via Shopify URL Redirects (pointing `/llms.txt` to a Shopify Files TXT upload) or a Cloudflare Worker/Route.

4. **Verify Your Live Score (0–100)**
   - Run `python3 scripts/audit_store.py https://yourstore.com/products/your-hero-sku`
   - Or audit visually at https://geo.berylkit.com/app
