from dotenv import load_dotenv

from ai_email_assistant.assistant import IncomingEmail, handle_incoming_email


def main() -> None:
    load_dotenv()

    print("=== AI Email Assistant ===")
    customer_name = input("Customer name: ").strip()
    customer_email = input("Customer email: ").strip()
    subject = input("Email subject: ").strip()
    print("Paste email body. End with an empty line:")

    lines: list[str] = []
    while True:
        line = input()
        if not line:
            break
        lines.append(line)

    email = IncomingEmail(
        customer_name=customer_name,
        customer_email=customer_email,
        subject=subject,
        body="\n".join(lines),
    )

    result = handle_incoming_email(email)
    print("\nDraft sent and logged successfully.")
    print("\nAI reply:\n")
    print(result["ai_reply"])


if __name__ == "__main__":
    main()
