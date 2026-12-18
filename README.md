# n8n AI Workflows

[![CI](https://github.com/WhisperVoidXAI/n8n-ai-workflows/actions/workflows/ci.yml/badge.svg)](https://github.com/WhisperVoidXAI/n8n-ai-workflows/actions/workflows/ci.yml)
![n8n](https://img.shields.io/badge/n8n-1.x-EA4B71)
![License](https://img.shields.io/badge/license-MIT-green)

Six ready-to-import **n8n** automations that put AI agents behind a Telegram bot: a personal assistant
that sends emails, a document-to-email forwarder, a customer-service bot for an auto-parts shop
(OpenAI and DeepSeek variants), a task extractor, a quiz grader and a CV screener. Every workflow is
sanitised (no keys, credential ids or personal addresses), documented with a flow diagram, and
validated automatically in CI.

<div dir="rtl">

**بالعربية:** ست أتمتات جاهزة للاستيراد في n8n تربط وكلاء ذكاء اصطناعي ببوت تيليجرام: مساعد شخصي يرسل رسائل البريد،
محوّل ملفات إلى البريد، بوت خدمة عملاء لمتجر قطع غيار سيارات (نسختا OpenAI و DeepSeek)، مستخرج مهام، مقيّم اختبارات،
وفارز سير ذاتية. لكل أتمتة ملف شرح ومخطط تدفق، وجميعها خالية من المفاتيح والبيانات الشخصية ويتم فحصها آلياً.

</div>

## Workflows

| # | Workflow | What it does | AI model | Integrations |
|---|---|---|---|---|
| 01 | [Telegram Personal Assistant](workflows/01-telegram-personal-assistant) | Chat assistant that drafts and sends emails after you confirm | OpenRouter | Telegram, Gmail |
| 02 | [Telegram File to Email](workflows/02-telegram-file-to-email) | Forwards documents sent to the bot as email attachments | — | Telegram, Gmail |
| 03 | [Auto Parts Sales Assistant](workflows/03-auto-parts-sales-assistant) | Customer-service bot with escalation to support by email | OpenAI / DeepSeek | Telegram, Gmail |
| 04 | [Telegram Task Extractor](workflows/04-telegram-task-extractor) | `/task …` messages → JSON task with resolved date and time | OpenRouter | Telegram |
| 05 | [Telegram Quiz Evaluator](workflows/05-telegram-quiz-evaluator) | Grades an answer against the reference: correct?, score, feedback | OpenRouter | Telegram |
| 06 | [Telegram Resume Screener](workflows/06-telegram-resume-screener) | Screens PDF CVs, emails HR about eligible candidates, replies to all | OpenRouter | Telegram, Gmail |

## Getting started

1. Run n8n (`npx n8n` or `docker run -it --rm -p 5678:5678 n8nio/n8n`) and open http://localhost:5678.
2. **Workflows → Import from File** and pick a `workflow.json`.
3. Create the credentials listed in the workflow's README (Telegram bot token from
   [@BotFather](https://t.me/BotFather), model API key, Gmail OAuth2) and select them on the highlighted nodes.
4. Replace the placeholder addresses (`…@your-company.com`) and activate the workflow.

## Quality checks

`tools/validate_workflows.py` statically checks every export:

- valid structure, unique node names and ids;
- every connection and every `$('Node name')` expression points to an existing node;
- exactly one trigger, and every node is wired into the flow;
- **no secrets** (bot tokens, API keys), credential ids, instance ids or real email addresses.

```bash
python tools/validate_workflows.py             # add --diagram to print Mermaid flowcharts
pytest -q
```

## What changed in v2

| Before | Now |
|---|---|
| A Telegram **bot token was hard-coded** in an HTTP Request URL | node removed; the Telegram node downloads files with the stored credential |
| Personal email address, credential ids and instance ids in the exports | placeholders only; checked in CI |
| Workflows named "My workflow 4" in folders `Project1…Project7` | descriptive names, one folder per workflow, README + diagram each |
| Auto-parts bot: all customers shared **one memory** and the agent received no message text | memory keyed on chat id; message passed explicitly |
| CV screener emailed HR the raw JSON for **every** CV, including rejected ones | parsed result, *Eligible?* branch, replies to every applicant |
| Task extractor could not resolve "tomorrow" (no current date) and could message any chat | current date in the prompt; unsafe tool removed |
| File forwarder ignored messages without files and never confirmed | guidance reply and confirmation added |

## License

[MIT](LICENSE) © WhisperVoidXAI
