# Telegram File to Email

<div dir="rtl">

يستقبل ملفاً عبر بوت تيليجرام ويرسله كمرفق بالبريد الإلكتروني (مثل طلبات الإجازة)، ثم يؤكد للمرسل.

</div>

Send a document to the bot and it is emailed as an attachment (e.g. leave requests to HR). Messages without a document get a hint; the sender gets a confirmation after the email is sent.

## Flow

```mermaid
flowchart LR
    n0(["Telegram Trigger"])
    n1{{"Has document?"}}
    n2["Download file"]
    n3["Email file"]
    n4["Ask for a document"]
    n5["Confirm to sender"]
    n0 --> n1
    n1 -->|true| n2
    n1 -->|false| n4
    n2 --> n3
    n3 --> n5
```

## Setup

1. In n8n: **Workflows → Import from File** → `workflow.json`.
2. Create these credentials and select them on the nodes that show a warning:
   - Telegram bot
   - Gmail OAuth2
3. Set the recipient and subject in **Email file** (default recipient: `requests@your-company.com`).
4. Activate the workflow and message your bot.

## Example

**User:** *(sends leave_request.pdf)* → email with the attachment is sent → **Bot:** ✅ تم إرسال ملفك بالبريد الإلكتروني بنجاح.

## Changes from the original version

- **Security:** removed an HTTP Request node whose URL contained the bot token in plain text — the Telegram *Get a file* node downloads the file itself
- Added replies for messages without a document and a confirmation after sending
- Personal email replaced with a placeholder
