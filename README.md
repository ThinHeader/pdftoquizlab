# pdftoquizlab

Turn lecture PDFs / notes into multiple-choice quizzes with explanations, then export **CSV** or a **Google Form**-friendly CSV.

- **Live preview:** https://pdftoquizlab.dongpouu.workers.dev
- **Stack:** Cloudflare Workers
- **Pricing:** $4.99 per document (Waffo one-shop-per-site; secrets not committed)
- **Locales:** English · 简体中文 · Español · العربية (RTL)
- **Policy:** `/#integrity` academic integrity page
- **Stop-loss:** see `docs/stoploss.md` (8 weeks from 2026-11-07)

## Quick start

```bash
cd .   # this repo root is the Worker project
npm i
npx wrangler dev
# deploy (after wrangler login) or via Cloudflare API:
npx wrangler deploy
```

## Layout

- `src/index.js` — Worker (HTML embedded + `/api/generate` demo + `/api/checkout` Waffo stub)
- `public/index.html` — source SPA (synced into the Worker embed on deploy rebuild)
- `docs/` — Waffo notes, stop-loss
- `keywords-v0.md` / `phase1-brief.md` — SEO / product brief

## Secrets (never commit)

`WAFFO_API_KEY` · `WAFFO_PRIVATE_KEY` · `WAFFO_PUBLIC_KEY` · `WAFFO_MERCHANT_ID`

Optional later: LLM / Workers AI key to replace demo question generation.
