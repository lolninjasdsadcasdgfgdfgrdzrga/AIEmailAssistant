import pytest

from ai_email_assistant.config import Settings


def test_validate_raises_for_missing_values() -> None:
    settings = Settings(
        openai_api_key="",
        openai_model="gpt-4.1-nano",
        notion_api_key="",
        notion_database_id="",
        brevo_api_key="",
        brevo_sender_email="",
        brevo_sender_name="AI",
    )

    with pytest.raises(ValueError):
        settings.validate()
