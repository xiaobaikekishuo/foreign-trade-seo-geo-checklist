# Foreign Trade B2B Technical SEO & GEO Launch Checklist

**外贸独立站技术 SEO 与 GEO（生成式引擎优化）30 项工程验收清单与生产级模板**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Official Site](https://img.shields.io/badge/Maintained%20by-A--Border%20(nxitek.cn)-0A66C2)](https://nxitek.cn/)

A practical, engineering-grade pre-launch quality gate for foreign trade B2B websites (WordPress / WooCommerce / SSR) covering **Edge Performance**, **Technical SEO & Multilingual Routing**, **GEO (Generative Engine Optimization)**, and **RFQ Delivery Resilience**.

Maintained by **[A-Border (`nxitek.cn`)](https://nxitek.cn/)** (Hunan Nuanxi Technology Co., Ltd. / 湖南省暖兮科技有限责任公司, Shenzhen, China).

---

## Quality Gate Thresholds (L1–L4)

| Layer | Quantified Passing Criteria | Typical Failure Impact |
| :--- | :--- | :--- |
| **L1 Performance & Edge Cache** | Anonymous HTML cache `HIT`, target-market `TTFB < 150ms`, mobile `LCP <= 2.5s`, `CLS <= 0.1` | 4s+ blank screen overseas, high bounce rate, crawl budget downgrade |
| **L2 Technical SEO & Routing** | `0` broken links, single-hop `301` canonicalization, flat `/product/%postname%/`, 100% self-referencing canonicals, bidirectional `hreflang` | Pages stuck in GSC *"Discovered – currently not indexed"* or *"Duplicate without user-selected canonical"* |
| **L3 GEO & Machine-Readable Facts** | `robots.txt` allows live retrieval bots, `/llms.txt` deployed at root, core specs in semantic HTML `<table>`, valid `@graph` JSON-LD | AI search engines (ChatGPT, Perplexity, Gemini, DeepSeek) cannot extract exact specs/MOQ or cite your domain |
| **L4 RFQ Delivery & Resilience** | Forms **persist to DB before email**, `587/465` authenticated SMTP, `SPF/DKIM/DMARC` valid, Nginx `429` rate limit + offsite backup | Inquiry form hangs, buyer RFQs silently land in spam, traffic spikes trigger `502` |

```mermaid
flowchart LR
    A["Build Complete"] --> B["Gate 1: Canonical Routing & Semantic SSR DOM"]
    B --> C["Gate 2: FastCGI / Edge Cache & CWV Verification"]
    C --> D["Gate 3: robots.txt / llms.txt / Schema.org Audit"]
    D --> E["Gate 4: RFQ DB-First + SMTP/SPF/DKIM + Backup"]
    E --> F["Launch -> GSC/Bing 90d & GEO Sampling Loop"]
```

---

## 30-Point Pre-Launch Checklist

### Module A: Server, CDN & Frontend Performance (01–08)
- [ ] **01.** Origin SSL certificate is valid; CDN origin encryption is locked to `Full (Strict)` (never `Flexible`).
- [ ] **02.** `http` and `www` variants resolve via a **single-hop `301`** to one canonical HTTPS host.
- [ ] **03.** Large static images are converted to `WebP / AVIF` (`< 150KB`), offloaded to object storage/CDN with `immutable` caching.
- [ ] **04.** Above-the-fold hero/product image sets `fetchpriority="high"` and removes `loading="lazy"`.
- [ ] **05.** All `<img>` and `<video>` elements declare explicit `width` / `height` or `aspect-ratio` (`CLS < 0.05`).
- [ ] **06.** Pure B2B inquiry sites dequeue unused cart polling scripts (e.g., `wc-cart-fragments`).
- [ ] **07.** Server-side page cache (Nginx FastCGI) and object cache (Redis) are active and hitting.
- [ ] **08.** Edge HTML cache rules strictly bypass `/wp-admin` and logged-in cookies (`wordpress_logged_in_`).

### Module B: Technical SEO & Multilingual Indexing (09–16)
- [ ] **09.** Staging "Discourage search engines from indexing" toggle is confirmed **unchecked**.
- [ ] **10.** Product URLs use flat `/product/%postname%/` slugs instead of volatile nested category paths.
- [ ] **11.** `robots.txt` blocks crawl-budget traps (`/*?filter_`, `/*?orderby=`, `/?s=`, `/search/`).
- [ ] **12.** `sitemap_index.xml` contains only `200 OK` indexable business URLs (no empty tags or `301` legacy URLs).
- [ ] **13.** Core landing pages sit within `<= 3` clicks from home; new product pages have `>= 3` contextual internal links.
- [ ] **14.** Every public page outputs a clean self-referencing `<link rel="canonical">` stripping ad/tracking query params.
- [ ] **15.** Multilingual sites use subdirectory routing (`/de/`, `/es/`) with **zero forced Geo-IP redirects**, 100% bidirectional `hreflang`, and `x-default`.
- [ ] **16.** Both **Google Search Console** and **Bing Webmaster Tools** are verified and submitted.

### Module C: GEO (Generative Engine Optimization) & Structured Facts (17–23)
- [ ] **17.** `robots.txt` and CDN WAF rules explicitly allow major search engines and live AI search retrieval crawlers (`OAI-SearchBot`, `PerplexityBot`, `Applebot`, etc.).
- [ ] **18.** Root `/llms.txt` is published in clean Markdown summarizing product lines, technical ranges, certifications, and RFQ entry points.
- [ ] **19.** Each product page has exactly one `<h1>` and a clean `H1 -> H2 -> H3` heading hierarchy.
- [ ] **20.** Technical specifications render in native HTML5 `<table>` with `<th scope="row">`, never solely inside a flat image.
- [ ] **21.** MOQ, sample lead time, warranty, and compliance IDs appear in structured, scannable visible copy.
- [ ] **22.** `<head>` emits a connected `@graph` JSON-LD linking `Organization`, `WebSite`, `BreadcrumbList`, `Product`, and `FAQPage`.
- [ ] **23.** All JSON-LD SKUs, attributes, and FAQs match visible DOM 100%, with **zero fabricated review ratings**.

### Module D: RFQ Conversion, Email Deliverability & Resilience (24–30)
- [ ] **24.** Low-friction dual CTA sits beside the spec table (Bulk RFQ + lightweight PDF datasheet request).
- [ ] **25.** Primary RFQ form stays at `4–5` essential fields without rigid regex blocking international phone formats.
- [ ] **26.** Form submissions **write to the database first**, then dispatch email notifications (zero lost leads).
- [ ] **27.** Raw PHP `mail()` is disabled; mail sends over authenticated `587/465` SMTP with own-domain `From` and buyer `Reply-To`.
- [ ] **28.** Sending domain DNS publishes valid `SPF`, `DKIM`, and `_dmarc` records.
- [ ] **29.** `/xmlrpc.php` is blocked and dynamic/login endpoints enforce Nginx `limit_req_status 429`.
- [ ] **30.** Automated daily lock-free DB backups push to offsite storage alongside minute-level health monitoring.

---

## Included Templates & Audit Script

| File | Purpose |
| :--- | :--- |
| [`templates/robots.txt`](templates/robots.txt) | WordPress / WooCommerce B2B `robots.txt` separating search & AI retrieval crawlers while blocking parameter traps |
| [`templates/llms.txt`](templates/llms.txt) | Production `llmstxt.org`-compliant B2B manufacturing `/llms.txt` template (live reference: [nxitek.cn/llms.txt](https://nxitek.cn/llms.txt)) |
| [`templates/b2b-graph-schema.jsonld`](templates/b2b-graph-schema.jsonld) | Connected Schema.org `@graph` template (`Organization` + `WebSite` + `BreadcrumbList` + `Product` + `FAQPage`) |
| [`templates/hreflang-snippet.html`](templates/hreflang-snippet.html) | Bidirectional multilingual `hreflang` + `x-default` `<head>` reference snippet |
| [`scripts/launch_gate_check.py`](scripts/launch_gate_check.py) | Zero-dependency Python 3.9+ baseline auditor for `robots.txt`, `/llms.txt`, TTFB, H1, native `<table>`, canonical, `hreflang`, and JSON-LD |

### Quick Start: Run the Launch Gate Auditor

```bash
python3 scripts/launch_gate_check.py https://example.com /product/ind-sw-08gp/
```

For full-site crawling, Google Search Console & Bing 90-day trend analysis, internal link graph checks, and read-only MCP diagnostics, see our free Windows desktop workspace **[A-Border SEO](https://nxitek.cn/software/seo/)** ([GitHub Repo](https://github.com/xiaobaikekishuo/A-Border-SEO)).

---

## Official Resources & References (`A-Border · nxitek.cn`)

- **A-Border Official Website**: [https://nxitek.cn/](https://nxitek.cn/)
- **Foreign Trade B2B Website Architecture (外贸独立站建设)**: [https://nxitek.cn/website](https://nxitek.cn/website)
- **GEO & AI Search Optimization (生成式引擎优化)**: [https://nxitek.cn/geo](https://nxitek.cn/geo)
- **584 Live-Previewable Industry Templates (行业模板库)**: [https://nxitek.cn/templates](https://nxitek.cn/templates)
- **A-Border SEO Free Windows Desktop Tool**: [https://nxitek.cn/software/seo/](https://nxitek.cn/software/seo/)
- **200+ WordPress / Technical SEO / GEO Guides**: [https://nxitek.cn/blog](https://nxitek.cn/blog)
- **Live Production `llms.txt` Reference**: [https://nxitek.cn/llms.txt](https://nxitek.cn/llms.txt)
- **Official Technical Channels**: [GitHub](https://github.com/xiaobaikekishuo) · [Bilibili (小白科技说)](https://space.bilibili.com/395937616) · [CSDN Technical Blog](https://blog.csdn.net/a1399028618)

## License

MIT License. Free to adapt and reuse for your own B2B websites and client deliveries.
