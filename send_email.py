import smtplib
from email.mime.text import MIMEText
from email.utils import formatdate, make_msgid, formataddr
import os


def send_summary_email(subject: str, body: str):
    sender = os.environ.get("KERBEROS_ID") + "@iitd.ac.in"
    password = os.environ.get("KERBEROS_PASS")
    recipient = sender

    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = formataddr(("Dekho Wo Aagaya", sender))
    msg["To"] = recipient
    msg["Date"] = formatdate(localtime=True)
    msg["Message-ID"] = make_msgid()

    # Correct IITD outgoing mail server (mailstore.iitd.ac.in is IMAP-only, incoming)
    SMTP_SERVER = "smtp.iitd.ac.in"
    SMTP_PORT = 465

    try:
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as server:
            server.login(sender, password)
            server.sendmail(sender, recipient, msg.as_string())
        print("✅ Summary email sent successfully!")
    except Exception as e:
        print("❌ Failed to send email:", e)