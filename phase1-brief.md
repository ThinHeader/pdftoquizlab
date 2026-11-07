# Phase 1 — QuizFromPDF 选题简报

日期：2026-11-07（Asia/Shanghai）
状态：词库 v0 已定；无现成仓库 / CF Worker / 专用域名。

## 一句话

上传 PDF/讲义 → 生成带解析的选择题 → 导出 Google Form 或 CSV。

## 用户与痛点

- 教师 / 助教 / 自习学生：手头已有 PDF 讲义或题库扫描件，想快速变成可测的多选题。
- 痛点：通用 AI quiz 站不吃 PDF 或导出弱；Google Form 手抄慢；学术场景怕「代考」争议 → 需要诚信政策与用途声明。

## 核心流程（唯一）

1. 上传 PDF（页数上限、抽文本）
2. 生成 N 道选择题 + 解析（可调难度/数量）
3. 预览编辑
4. 导出 Google Form 链接或 CSV/下载
5. 按次扣费（Waffo）

## 技术栈（按档案）

- Cloudflare Workers（前端+API）
- Waffo 一站一店收款
- 站内英文；运营沟通中文
- 8 周零有效单 → 止损停加页

## 不做清单

- 不硬刚「ai quiz generator」大词首页
- 不做通用聊天 / 全科刷题社区
- 不做代考、闭卷答案库；学术诚信页必上
- 域名避免已占的 pdftoquiz.com / pdfquiz.com

## 现状盘点

- Origin：无 quiz 相关仓
- Cloudflare Workers：当前账号无脚本
- Vercel：仅有无关 project-9fyvu
- 收款：待接 Waffo（一站一店）

## 下一步待你拍板

1. 产品短名 + 可注册域名
2. 是否立刻脚手架 CF Workers MVP（上传→出题 stub→CSV）
3. 词库标为「正式」后交给开拓者二次精筛（可选）

## 域名核验（Cloudflare Registrar，2026-11-07）

| 域名 | 可注册 | 首年/续费 USD | 备注 |
|------|--------|---------------|------|
| pdftoquizlab.com | ✅ | 11.17 / 11.17 | **推荐**：贴合主词 pdf to quiz，.com，避开已占的 pdftoquiz.com |
| quizfrompdf.app | ✅ | 8.20 / 14.20 | 与 bot 名一致；.app 略弱于 .com |
| lecturequiz.ai | ✅ | 80 / 80 | 贵；且 lecturequiz.com 已有竞品站 |

定价产品侧锁定：约 **$4.99 / 文档**；Waffo 一站一店；CF Workers；学术诚信页；8 周止损。
