# AI Email Assistant (OpenAI + Notion + Brevo)

This project gives you an AI assistant that:
1. Reads **background context files** about your company and preferred behavior.
2. Uses **OpenAI API** (default: cheapest model `gpt-4.1-nano`) to draft a reply.
3. Sends the reply with **Brevo**.
4. Logs the conversation in **Notion CRM**.

## What you asked for
- ✅ File-based company knowledge base (`company_context/` folder).
- ✅ CRM connection (Notion database entry for each handled email).
- ✅ OpenAI API key support with configurable model (defaults to cheapest model).
- ✅ Brevo email sending integration.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
cp .env.example .env
```

Fill in `.env` values.

## Notion CRM database structure
Create a Notion database with at least these properties:
- `Name` (Title)
- `Email` (Email)
- `Subject` (Rich text)
- `Status` (Select) — include option `Replied`

## Add company knowledge
Add files in `company_context/`:
- `company_overview.md`
- `products.txt`
- `support_rules.md`
- `tone_of_voice.md`

All `.txt` and `.md` files are automatically loaded and passed to the model.

## Run

```bash
PYTHONPATH=src python run_assistant.py
```

Then enter:
- Customer name
- Customer email
- Subject
- Body

The script will:
1. Generate AI reply.
2. Send email via Brevo.
3. Create CRM entry in Notion.

## Main files
- `src/ai_email_assistant/assistant.py` — orchestration flow.
- `src/ai_email_assistant/ai_client.py` — OpenAI call.
- `src/ai_email_assistant/notion_crm.py` — Notion CRM write.
- `src/ai_email_assistant/brevo_mailer.py` — Brevo send.
- `src/ai_email_assistant/knowledge.py` — context-file loading.

## Notes
- For production, expose this through a webhook endpoint for inbound emails.
- You can keep `OPENAI_MODEL=gpt-4.1-nano` for lowest cost, or switch models anytime.
