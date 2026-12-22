from imapclient import IMAPClient
import pyzmail
from datetime import datetime, timedelta, date
from email.utils import parsedate_to_datetime
import re

SERVER = "mailstore.iitd.ac.in"


def fetch_latest_emails(username: str, password: str) -> list[dict]:
    emails = []
    server = IMAPClient(SERVER, ssl=True)

    try:
        server.login(username, password)
        server.select_folder("INBOX")

        # Fetch only emails from yesterday onwards (server-side filter)
        search_date = date.today() - timedelta(days=1)
        messages = server.search(["SINCE", search_date.strftime("%d-%b-%Y")])

        # Exact rolling 24-hour cutoff
        cutoff = datetime.now().astimezone() - timedelta(days=1)

        for uid in reversed(messages):
            try:
                raw_message = server.fetch([uid], ["BODY[]"])

                if uid not in raw_message:
                    continue

                message = pyzmail.PyzMessage.factory(raw_message[uid][b"BODY[]"])

                # Parse email date
                date_str = message.get_decoded_header("date")
                email_time = parsedate_to_datetime(date_str)

                if email_time.tzinfo is None:
                    email_time = email_time.replace(tzinfo=cutoff.tzinfo)

                # Keep only last 24 hours
                if email_time < cutoff:
                    continue

                # Extract body
                if message.text_part:
                    body = message.text_part.get_payload().decode(
                        message.text_part.charset or "utf-8",
                        errors="ignore"
                    )
                elif message.html_part:
                    body = message.html_part.get_payload().decode(
                        message.html_part.charset or "utf-8",
                        errors="ignore"
                    )
                else:
                    body = ""
                body = re.sub(r"<[^>]+>", "", body)
                body = re.sub(r"\s+", " ", body).strip()
                body = body[:400].rsplit(" ", 1)[0]

                emails.append({"subject": message.get_subject(),
                "body": body
                })

            except Exception:
                # Skip problematic email and continue
                continue

    except Exception as e:
        print("❌ Email fetch failed:", e)

    finally:
        try:
            server.logout()
        except:
            pass

    return emails