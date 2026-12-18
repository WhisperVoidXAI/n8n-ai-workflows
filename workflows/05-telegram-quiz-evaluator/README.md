# Telegram Quiz Evaluator

<div dir="rtl">

يقيّم إجابة الطالب على سؤال اختبار مقارنةً بالإجابة النموذجية، ويعطي درجة من 10 وتغذية راجعة تعليمية.

</div>

Send a question, the reference answer and the student's answer in one message; the bot returns whether it is correct, a 0–10 score and short educational feedback. Semantically correct answers with different wording are accepted.

## Flow

```mermaid
flowchart LR
    n0(["Telegram Trigger"])
    n1["AI Agent"]
    n2["Simple Memory"]
    n3["OpenRouter Chat Model"]
    n4["Reply with evaluation"]
    n0 --> n1
    n2 -.->|memory| n1
    n3 -.->|languageModel| n1
    n1 --> n4
```

## Setup

1. In n8n: **Workflows → Import from File** → `workflow.json`.
2. Create these credentials and select them on the nodes that show a warning:
   - Telegram bot
   - OpenRouter API key
3. No other configuration is needed.
4. Activate the workflow and message your bot.

## Example

**You:** Question: What is photosynthesis? Correct answer: Plants turning light into chemical energy. Student answer: plants make food from sunlight
**Bot:** `{"correct": true, "score": 8, "feedback": "…"}`

## Changes from the original version

- Renamed nodes and workflow; credential references removed
