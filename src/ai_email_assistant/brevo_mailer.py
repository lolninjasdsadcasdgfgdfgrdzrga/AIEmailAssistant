import requests


BREVO_SEND_URL = "https://api.brevo.com/v3/smtp/email"


def send_email(
    api_key: str,
    sender_email: str,
    sender_name: str,
    to_email: str,
    to_name: str,
    subject: str,
    reply_body: str,
) -> dict:
    payload = {
        "sender": {"name": sender_name, "email": sender_email},
        "to": [{"email": to_email, "name": to_name or to_email}],
        "subject": subject,
        "htmlContent": f"<p>{reply_body.replace(chr(10), '<br/>')}</p>",
    }
    headers = {
        "accept": "application/json",
        "api-key": api_key,
        "content-type": "application/json",
    }
    resp = requests.post(BREVO_SEND_URL, json=payload, headers=headers, timeout=30)
    resp.raise_for_status()
    return resp.json()
