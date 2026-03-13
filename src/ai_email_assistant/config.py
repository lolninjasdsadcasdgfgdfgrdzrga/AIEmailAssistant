from dataclasses import dataclass
import os


@dataclass
class Settings:
    openai_api_key: str
    openai_model: str
    notion_api_key: str
    notion_database_id: str
    brevo_api_key: str
    brevo_sender_email: str
    brevo_sender_name: str


    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            openai_api_key=os.getenv("OPENAI_API_KEY", ""),
            openai_model=os.getenv("OPENAI_MODEL", "gpt-4.1-nano"),
            notion_api_key=os.getenv("NOTION_API_KEY", ""),
            notion_database_id=os.getenv("NOTION_DATABASE_ID", ""),
            brevo_api_key=os.getenv("BREVO_API_KEY", ""),
            brevo_sender_email=os.getenv("BREVO_SENDER_EMAIL", ""),
            brevo_sender_name=os.getenv("BREVO_SENDER_NAME", "AI Support"),
        )

    def validate(self) -> None:
        required = {
            "OPENAI_API_KEY": self.openai_api_key,
            "NOTION_API_KEY": self.notion_api_key,
            "NOTION_DATABASE_ID": self.notion_database_id,
            "BREVO_API_KEY": self.brevo_api_key,
            "BREVO_SENDER_EMAIL": self.brevo_sender_email,
        }
        missing = [name for name, value in required.items() if not value]
        if missing:
            raise ValueError(f"Missing required env vars: {', '.join(missing)}")
