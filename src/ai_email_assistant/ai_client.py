from openai import OpenAI


SYSTEM_PROMPT_TEMPLATE = """You are an email support assistant for a company.
Your tasks:
1. Write a concise, helpful, professional reply.
2. Follow the company tone and policy from the provided context.
3. If information is missing, ask a short clarifying question.
4. Never invent promises or pricing if unknown.

Company context:
{company_context}
"""


def generate_reply(
    api_key: str,
    model: str,
    company_context: str,
    customer_email_subject: str,
    customer_email_body: str,
) -> str:
    client = OpenAI(api_key=api_key)
    system_prompt = SYSTEM_PROMPT_TEMPLATE.format(
        company_context=company_context or "No company context provided."
    )

    user_prompt = (
        f"Customer subject: {customer_email_subject}\n"
        f"Customer email:\n{customer_email_body}\n\n"
        "Draft the email reply body only."
    )

    response = client.responses.create(
        model=model,
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.4,
    )

    return response.output_text.strip()
