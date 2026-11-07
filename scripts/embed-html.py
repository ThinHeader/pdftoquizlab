#!/usr/bin/env python3
"""Rebuild src/index.js from public/*.html (INDEX + legal pages)."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
SRC = ROOT / "src" / "index.js"

index_html = (PUBLIC / "index.html").read_text()
privacy_html = (PUBLIC / "privacy.html").read_text()
refund_html = (PUBLIC / "refund.html").read_text()
legal_html = (PUBLIC / "legal.html").read_text()
aup_html = (PUBLIC / "aup.html").read_text()

def js_str(s):
    return json.dumps(s, ensure_ascii=False)

# Keep logic in sync with last build — re-run the same template used above by importing
# For maintainability we regenerate the full worker file here.
worker = f'''/** PDF to Quiz Lab — single-file Worker (built from public/*.html) */
const INDEX_HTML = {js_str(index_html)};
const PRIVACY_HTML = {js_str(privacy_html)};
const REFUND_HTML = {js_str(refund_html)};
const LEGAL_HTML = {js_str(legal_html)};
const AUP_HTML = {js_str(aup_html)};

const LEGAL_PAGES = {{
  "/privacy": PRIVACY_HTML,
  "/privacy.html": PRIVACY_HTML,
  "/refund": REFUND_HTML,
  "/refund.html": REFUND_HTML,
  "/legal": LEGAL_HTML,
  "/legal.html": LEGAL_HTML,
  "/terms": LEGAL_HTML,
  "/terms.html": LEGAL_HTML,
  "/aup": AUP_HTML,
  "/aup.html": AUP_HTML,
}};

function html(body) {{
  return new Response(body, {{
    headers: {{
      "content-type": "text/html; charset=utf-8",
      "cache-control": "no-store",
    }},
  }});
}}

export default {{
  async fetch(request, env) {{
    const url = new URL(request.url);
    const path = url.pathname.replace(/\\/+$/, "") || "/";

    if (path === "/api/health") {{
      return Response.json({{
        ok: true,
        name: "pdftoquizlab",
        pricing: {{ perDocumentUsd: 4.99 }},
        locales: ["en", "zh", "es", "ar"],
        exports: ["csv", "google-form"],
        pages: ["/privacy", "/refund", "/legal", "/aup"],
        productIdEnv: "WAFFO_PRODUCT_ID",
        productIdDefault: "pdf-to-quiz-1doc",
      }});
    }}

    if (path === "/api/generate" && request.method === "POST") {{
      return handleGenerate(request);
    }}

    if (path === "/api/checkout" && request.method === "POST") {{
      return handleCheckout(request, env);
    }}

    if (path === "/academic-integrity") {{
      return new Response(null, {{ status: 302, headers: {{ Location: "/#integrity" }} }});
    }}

    if (LEGAL_PAGES[path]) {{
      return html(LEGAL_PAGES[path]);
    }}

    if (path === "/" || path === "/index.html") {{
      return html(INDEX_HTML);
    }}

    return new Response("Not found", {{
      status: 404,
      headers: {{ "content-type": "text/plain; charset=utf-8", "cache-control": "no-store" }},
    }});
  }},
}};

async function handleGenerate(request) {{
  let body;
  try {{
    body = await request.json();
  }} catch {{
    return Response.json({{ error: "invalid_json" }}, {{ status: 400 }});
  }}

  const text = String(body.text || "").trim();
  const count = Math.min(Math.max(Number(body.count) || 5, 1), 20);
  if (text.length < 40) {{
    return Response.json(
      {{ error: "text_too_short", message: "Paste at least ~40 characters of lecture notes or PDF text." }},
      {{ status: 400 }}
    );
  }}

  const questions = buildDemoQuestions(text, count);
  return Response.json({{
    ok: true,
    mode: "demo",
    note: "Deterministic demo generator (no LLM key).",
    questions,
  }});
}}

function buildDemoQuestions(text, count) {{
  const sentences = text
    .replace(/\\s+/g, " ")
    .split(/(?<=[.!?。！？])\\s+/)
    .map((s) => s.trim())
    .filter((s) => s.length > 30);
  const pool = sentences.length ? sentences : [text.slice(0, 280)];
  const out = [];
  for (let i = 0; i < count; i++) {{
    const src = pool[i % pool.length];
    const topic = src.slice(0, 72).replace(/["\\n]/g, " ").trim();
    const correct = "It is supported by the uploaded material.";
    out.push({{
      id: `q${{i + 1}}`,
      question: `Based on the notes, which statement best matches: “${{topic}}${{topic.length >= 72 ? "…" : ""}}”?`,
      choices: [
        correct,
        "It contradicts the uploaded material.",
        "The notes do not mention this topic at all.",
        "This is only true in a different subject area.",
      ],
      answerIndex: 0,
      explanation: `Derived from: ${{src.slice(0, 180)}}${{src.length > 180 ? "…" : ""}}`,
    }});
  }}
  return out;
}}

async function handleCheckout(request, env) {{
  let body = {{}};
  try {{
    body = await request.json();
  }} catch {{}}

  const productId = env.WAFFO_PRODUCT_ID || body.product || "pdf-to-quiz-1doc";

  if (!env.WAFFO_API_KEY || !env.WAFFO_PRIVATE_KEY || !env.WAFFO_MERCHANT_ID) {{
    return Response.json(
      {{
        ok: false,
        mock: true,
        priceUsd: 4.99,
        productId,
        message:
          "Waffo secrets not configured. Create one store for this site only, then set WAFFO_API_KEY, WAFFO_PRIVATE_KEY, WAFFO_PUBLIC_KEY, WAFFO_MERCHANT_ID, WAFFO_PRODUCT_ID.",
        next: [
          "waffo: one site one store",
          "product: PDF to Quiz — 1 document @ $4.99",
          "wrangler secret put WAFFO_API_KEY",
          "wrangler secret put WAFFO_PRIVATE_KEY",
          "wrangler secret put WAFFO_PUBLIC_KEY",
          "wrangler secret put WAFFO_MERCHANT_ID",
          "wrangler secret put WAFFO_PRODUCT_ID  # defaults to pdf-to-quiz-1doc if unset",
          "optional: WAFFO_ENV=sandbox|live",
        ],
        echo: body,
      }},
      {{ status: 501 }}
    );
  }}

  return Response.json(
    {{ ok: false, error: "waffo_client_not_implemented", priceUsd: 4.99, productId }},
    {{ status: 501 }}
  );
}}
'''

SRC.write_text(worker)
print(f"Wrote {SRC} ({SRC.stat().st_size} bytes)")
