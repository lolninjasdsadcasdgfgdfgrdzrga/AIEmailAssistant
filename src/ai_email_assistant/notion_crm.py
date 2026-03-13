from notion_client import Client


def create_crm_entry(
    notion_api_key: str,
    database_id: str,
    customer_name: str,
    customer_email: str,
    email_subject: str,
    email_body: str,
    ai_reply: str,
) -> dict:
    client = Client(auth=notion_api_key)
    return client.pages.create(
        parent={"database_id": database_id},
        properties={
            "Name": {"title": [{"text": {"content": customer_name or "Unknown customer"}}]},
            "Email": {"email": customer_email or None},
            "Subject": {"rich_text": [{"text": {"content": email_subject}}]},
            "Status": {"select": {"name": "Replied"}},
        },
        children=[
            {
                "object": "block",
                "type": "heading_3",
                "heading_3": {"rich_text": [{"text": {"content": "Original email"}}]},
            },
            {
                "object": "block",
                "type": "paragraph",
                "paragraph": {"rich_text": [{"text": {"content": email_body[:1800]}}]},
            },
            {
                "object": "block",
                "type": "heading_3",
                "heading_3": {"rich_text": [{"text": {"content": "AI draft reply"}}]},
            },
            {
                "object": "block",
                "type": "paragraph",
                "paragraph": {"rich_text": [{"text": {"content": ai_reply[:1800]}}]},
            },
        ],
    )
