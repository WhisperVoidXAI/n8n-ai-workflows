# Telegram Resume Screener

<div dir="rtl">

يستقبل السير الذاتية (PDF) عبر تيليجرام، ويقيّم أهلية المرشح لوظيفة في الذكاء الاصطناعي، ويرسل ملخصاً لفريق الموارد البشرية عن المرشحين المؤهلين فقط، ويرد على كل متقدم.

</div>

Candidates send their CV as a PDF. The text is extracted and screened by an LLM against the role's requirements (a degree in AI or a related field). Eligible candidates are summarised in an email to HR; every applicant gets a reply.

## Flow

```mermaid
flowchart LR
    n0(["Telegram Trigger"])
    n1["Extract PDF text"]
    n2["Email HR"]
    n3["Download CV"]
    n4["Screen CV"]
    n5["OpenRouter Chat Model"]
    n6{{"Is a document?"}}
    n7["Ask for CV"]
    n8["Parse screening result"]
    n9{{"Eligible?"}}
    n10["Tell candidate: shortlisted"]
    n11["Tell candidate: not matched"]
    n0 --> n6
    n1 --> n4
    n3 --> n1
    n5 -.->|languageModel| n4
    n4 --> n8
    n6 -->|true| n3
    n6 -->|false| n7
    n8 --> n9
    n9 -->|true| n2
    n9 -->|true| n10
    n9 -->|false| n11
```

## Setup

1. In n8n: **Workflows → Import from File** → `workflow.json`.
2. Create these credentials and select them on the nodes that show a warning:
   - Telegram bot
   - OpenRouter API key
   - Gmail OAuth2
3. Adjust the eligibility rules in **Screen CV** and the HR address in **Email HR** (default `hr@your-company.com`).
4. Activate the workflow and message your bot.

## Example

**Candidate:** *(sends cv.pdf)* → **Bot:** ✅ تم ترشيح سيرتك الذاتية… (and HR receives a summary)

## Changes from the original version

- **Bug:** HR was emailed for *every* CV, including rejected ones, and the email body was the raw JSON — a parser and an *Eligible?* branch now send a proper email only for eligible candidates
- Applicants now get a reply whether or not they are shortlisted
- Personal email replaced with a placeholder
