#!/usr/bin/env node
/** Rebuild src/index.js embeds from public/*.html — run: node scripts/embed-html.mjs */
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { spawnSync } from "node:child_process";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const r = spawnSync("python3", [join(root, "scripts", "embed-html.py")], { stdio: "inherit" });
process.exit(r.status ?? 1);
