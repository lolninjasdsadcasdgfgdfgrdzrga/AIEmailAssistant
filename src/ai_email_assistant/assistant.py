from dataclasses import dataclass

from .ai_client import generate_reply
from .brevo_mailer import send_email
from .config import Settings
from .knowledge import load_company_context
from .notion_crm import create_crm_entry


@dataclass
class IncomingEmail:
    customer_name: str
    customer_email: str
    subject: str
    body: str


def handle_incoming_email(email: IncomingEmail, context_dir: str = "company_context") -> dict:
    settings = Settings.from_env()
    settings.validate()

    context = load_company_context(context_dir)
    reply = generate_reply(
        api_key=settings.openai_api_key,
        model=settings.openai_model,
        company_context=context,
        customer_email_subject=email.subject,
        customer_email_body=email.body,
    )

    brevo_result = send_email(
        api_key=settings.brevo_api_key,
        sender_email=settings.brevo_sender_email,
        sender_name=settings.brevo_sender_name,
        to_email=email.customer_email,
        to_name=email.customer_name,
        subject=f"Re: {email.subject}",
        reply_body=reply,
    )

    notion_result = create_crm_entry(
        notion_api_key=settings.notion_api_key,
        database_id=settings.notion_database_id,
        customer_name=email.customer_name,
        customer_email=email.customer_email,
        email_subject=email.subject,
        email_body=email.body,
        ai_reply=reply,
    )

    return {
        "ai_reply": reply,
        "brevo": brevo_result,
        "notion": notion_result,
    }
