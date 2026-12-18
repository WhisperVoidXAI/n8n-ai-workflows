# Auto Parts Sales Assistant

<div dir="rtl">

بوت خدمة عملاء لمتجر قطع غيار سيارات أمريكية: يجيب عن أسئلة المنتجات والأسعار، ويحوّل الاستفسار لفريق الدعم بالبريد عند طلب العميل صراحة. متوفر بنسختين: OpenAI و DeepSeek.

</div>

Customer-service bot for an auto-parts shop. It answers product questions in a friendly, professional tone, never sends external links, and escalates to the support team by email only when the customer explicitly asks. Two interchangeable variants: `workflow.openai.json` (gpt-5-mini) and `workflow.deepseek.json`.

## Flow

```mermaid
flowchart LR
    n0["Email support team"]
    n1["AI Agent"]
    n2["Simple Memory"]
    n3["Reply to customer"]
    n4(["Telegram Trigger"])
    n5["DeepSeek Chat Model"]
    n0 -.->|tool| n1
    n2 -.->|memory| n1
    n1 --> n3
    n4 --> n1
    n5 -.->|languageModel| n1
```

## Setup

1. In n8n: **Workflows → Import from File** → `workflow.deepseek.json` / `workflow.openai.json`.
2. Create these credentials and select them on the nodes that show a warning:
   - Telegram bot
   - OpenAI **or** DeepSeek API key
   - Gmail OAuth2
3. Edit the shop name, address and policies in the **AI Agent** system message, and the support address in **Email support team** (default `support@your-company.com`).
4. Activate the workflow and message your bot.

## Example

**Customer:** Do you have brake pads for a 2018 Ford F-150?
**Customer:** Send my question to technical support → email to support + reassuring reply.

## Changes from the original version

- **Bug:** conversation memory was keyed on the whole `chat` object, so every customer shared one memory — now keyed on `chat.id`
- **Bug:** the agent expected a `chatInput` field the Telegram trigger does not provide — it now reads the message text explicitly
- The two near-identical workflows are grouped as variants of one project
