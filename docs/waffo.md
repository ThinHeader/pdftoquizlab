# Waffo 一站一店（pdftoquizlab）

- 产品价：**$4.99 / 文档**（one-time payment）
- 环境：Sandbox `https://api-sandbox.waffo.com` · Prod `https://api.waffo.com`
- 下单：`POST /api/v1/order/create`
- 头：`X-API-KEY` · `X-SIGNATURE`（SHA256WithRSA 签原始 JSON body）· `X-API-VERSION: 1.0.0`
- Secrets（勿入库）：`WAFFO_API_KEY` `WAFFO_PRIVATE_KEY` `WAFFO_PUBLIC_KEY` `WAFFO_MERCHANT_ID` `WAFFO_ENV`
- Webhook：验 `X-SIGNATURE`（Waffo 公钥 + 原始 body）后再发权益
- 参考：https://waffo.com/docs/en/developer-docs/getting-started/quickstart
