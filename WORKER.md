# pdftoquizlab (Cloudflare Worker)

Live preview: https://pdftoquizlab.dongpouu.workers.dev

## Features
- Locales: English, 简体中文, Español, العربية (RTL)
- Demo MCQ generation from pasted notes/PDF text
- CSV + Google Form CSV export
- $4.99/doc checkout stub (Waffo)
- Academic integrity: `/#integrity`

## Local
```bash
cd /workspace/quizfrompdf/worker
npm i
npx wrangler dev
```

## Deploy
Prefer Cloudflare API / MCP upload (see parent deploy). Or after `wrangler login`:
```bash
npx wrangler deploy
```

## Secrets (later)
`WAFFO_API_KEY` `WAFFO_PRIVATE_KEY` `WAFFO_PUBLIC_KEY` `WAFFO_MERCHANT_ID`
