import re
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
from filter_emails import filter_emails
from fetch_emails import fetch_latest_emails
from summarize_emails import summarize_emails
from send_email import send_summary_email

print("🔧 Working on it boss😊...")


def clean_for_terminal(text: str) -> str:
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"\*(.*?)\*", r"\1", text)
    text = re.sub(r"(?m)^(\s*)[\*\-]\s+", r"\1• ", text)
    text = re.sub(r"(?m)^#+\s*", "", text)
    text = re.sub(r"(?m)^[\-\*_]{2,}\s*$", "", text)
    text = re.sub(r"\n(\s*•)", r"\n\n\1", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def run_daily_summary():
    username = os.environ.get("KERBEROS_ID")
    password = os.environ.get("KERBEROS_PASS")

    if not username or not password:
        print("❌ KERBEROS_ID or KERBEROS_PASS environment variable not set.")
        return

    print("\n📥 Fetching latest emails...")
    emails = fetch_latest_emails(username, password)
    emails = filter_emails(emails)

    if not emails:
        print("⚠️ No emails found in the last 24 hours.")
        return

    print(f"✅ Got {len(emails)} emails.")

    summary = summarize_emails(emails)

    print("✅ Summary ready.")

    summary = clean_for_terminal(summary)

    today = datetime.now().strftime("%A, %d %B %Y")
    subject = f"📋 Daily Email Summary — {today}"

    print("📤 Sending email...")
    send_summary_email(subject, summary)



if __name__ == "__main__":
    run_daily_summary()