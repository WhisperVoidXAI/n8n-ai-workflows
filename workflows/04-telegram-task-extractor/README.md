# Telegram Task Extractor

<div dir="rtl">

يحوّل رسائل تبدأ بـ ‎/task‎ إلى مهمة منظمة بصيغة JSON (الوصف، التاريخ، الوقت) مع فهم التواريخ النسبية مثل "غداً".

</div>

Messages containing `/task` are converted into structured JSON — description, date and time — with relative dates ("tomorrow", "next Monday") resolved against today's date.

## Flow

```mermaid
flowchart LR
    n0(["Telegram Trigger"])
    n1{{"Is /task command?"}}
    n2["AI Agent"]
    n3["Simple Memory"]
    n4["OpenRouter Chat Model"]
    n5["Reply with task"]
    n0 --> n1
    n1 -->|true| n2
    n3 -.->|memory| n2
    n4 -.->|languageModel| n2
    n2 --> n5
```

## Setup

1. In n8n: **Workflows → Import from File** → `workflow.json`.
2. Create these credentials and select them on the nodes that show a warning:
   - Telegram bot
   - OpenRouter API key
3. No other configuration is needed.
4. Activate the workflow and message your bot.

## Example

**You:** /task call the supplier tomorrow at 4pm
**Bot:** `{"task": "Call the supplier", "date": "2026-12-19", "time": "16:00"}`

## Changes from the original version

- **Bug:** the model was never told today's date, so "tomorrow" could not be resolved — the prompt now includes it
- Removed a Telegram tool that let the model message *any* chat id (and duplicated the reply)
