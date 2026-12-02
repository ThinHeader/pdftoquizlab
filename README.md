# PDF to Quiz Lab (`pdftoquizlab`)

Lecture PDF / notes → multiple-choice quiz + explanations → CSV / Google Form export.  
**$4.99 per document** · Cloudflare Workers · Waffo one-shop-per-site.

## Preview

- **Live preview:** https://pdftoquizlab.dongpouu.workers.dev
- **Custom domain preference (not purchased yet):** `pdftoquizlab.dongpouu.top`
- Policy pages: [/privacy](https://pdftoquizlab.dongpouu.workers.dev/privacy) · [/refund](https://pdftoquizlab.dongpouu.workers.dev/refund) · [/legal](https://pdftoquizlab.dongpouu.workers.dev/legal) · [/aup](https://pdftoquizlab.dongpouu.workers.dev/aup)
- Academic integrity: https://pdftoquizlab.dongpouu.workers.dev/#integrity
- Unknown paths return **404** (no SPA catch-all)

## Stack

- Cloudflare Workers (single-module Worker; HTML embedded from `public/`)
- Locales: English, 简体中文, Español, العربية
- Exports: CSV · Google Form CSV template
- Payments: **Waffo** — one store dedicated to this site only (do not share stores across sites)

## Secrets (never commit)

Set via `wrangler secret put` (or Cloudflare dashboard) on Worker `pdftoquizlab`:

| Secret | Purpose |
|--------|---------|
| `WAFFO_API_KEY` | Waffo API key for this site’s store |
| `WAFFO_PRIVATE_KEY` | Signing / private key |
| `WAFFO_PUBLIC_KEY` | Public key |
| `WAFFO_MERCHANT_ID` | Merchant / store id |
| `WAFFO_ENV` | Optional: `sandbox` or `live` |
| `WAFFO_PRODUCT_ID` | Product Short ID for the **$4.99 one-document** SKU |

### Product ID wiring

- Env name: **`WAFFO_PRODUCT_ID`**
- Default if unset: **`pdf-to-quiz-1doc`**
- Checkout client currently posts `{ product: 'pdf-to-quiz-1doc', amount: 4.99 }`
- Worker resolves: `env.WAFFO_PRODUCT_ID || body.product || 'pdf-to-quiz-1doc'`
- Alias note: you may also think of this as `WAFFO_PRODUCT_ID_DOC` / `PRODUCT_ID_PDF_TO_QUIZ` — the **code env name is `WAFFO_PRODUCT_ID`**.

## Local rebuild

```bash
# After editing public/*.html
python3 scripts/embed-html.py
```

Deploy uses Cloudflare API / MCP (wrangler may not be logged in on the shared box). Account: `12f453f9348b662c499a12da2bdc3a8c` · workers.dev subdomain under `dongpouu`.

## Docs

- Stop-loss: see `docs/stoploss.md` in the repo root (8 weeks, zero paid orders → freeze marketing)
- Academic integrity pointer in-app at `/#integrity`

## Support

`support@pdftoquizlab.dongpouu.top`

---

## Support

If this project helped you, buy me a coffee:/n/n<p align="center"><img src="docs/donate.jpg" alt="WeChat tip QR" width="280"></p>

## License

Source available, non-commercial only: [CC BY-NC-SA 4.0](LICENSE) (Attribution-NonCommercial-ShareAlike). For commercial licensing, open an issue.
