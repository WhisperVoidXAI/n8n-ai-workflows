# Telegram Personal Assistant

<div dir="rtl">

مساعد شخصي على تيليجرام يفهم طلباتك ويرسل رسائل بريد إلكتروني نيابة عنك بعد تأكيدك.

</div>

Chat with an AI agent on Telegram. It keeps a short conversation memory per chat and can draft and send emails through a Gmail tool — it shows you the recipient, subject and body first and only sends after you confirm.

## Flow

```mermaid
flowchart LR
    n0(["Telegram Trigger"])
    n1["AI Agent"]
    n2["OpenRouter Chat Model"]
    n3["Simple Memory"]
    n4["Send a text message"]
    n5["Send a message in Gmail"]
    n0 --> n1
    n2 -.->|languageModel| n1
    n3 -.->|memory| n1
    n1 --> n4
    n5 -.->|tool| n1
```

## Setup

1. In n8n: **Workflows → Import from File** → `workflow.json`.
2. Create these credentials and select them on the nodes that show a warning:
   - Telegram bot (from @BotFather)
   - OpenRouter API key (any chat model)
   - Gmail OAuth2
3. No other configuration is needed.
4. Activate the workflow and message your bot.

## Example

**You:** Email sara@example.com that the meeting moves to 3 pm
**Bot:** To: sara@example.com · Subject: Meeting time change · Body: … — send it?
**You:** yes → **Bot:** ✅ Sent.

## Changes from the original version

- System prompt rewritten: confirm before sending, never guess recipients (the old prompt also promised a WhatsApp feature that did not exist)
- Credential references and instance id removed
