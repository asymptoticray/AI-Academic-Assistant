from typing import List

# Emails that should almost always be ignored for a 1st year B.Tech student
IGNORE_KEYWORDS = [
    "phd",
    "viva",
    "thesis"
    "faculty recruitment",
    "faculty position",
    "convocation",
    "graduating students",
    "alumni",
    "retirement",
    "associate professor",
    "professor recruitment",
    "one-time passcode",
    "one time passcode",
    "otp",
    "verification code",
    "verify your email",
    "verification",
    "thanks for using",
    "education access",
    "internship",
    "placement",
    "profile preference",
    "training and placement",
    "t&p",
    "ppo",
    "pre placement",
]

# Emails that are usually relevant
IMPORTANT_KEYWORDS = [
    "assignment",
    "quiz",
    "exam",
    "moodle",
    "deadline",
    "registration",
    "course",
    "erp",
    "hostel",
    "mess",
    "fee",
    "lab",
    "lecture",
    "timetable",
    "class",
    "freshers",
    "first year",
    "undergraduate",
    "ug",
    "col1000",
    "mep1000",
]

def filter_emails(emails: List[dict]) -> List[dict]:
    """
    Remove obviously irrelevant emails before sending them to Gemini.
    """

    filtered = []

    for email in emails:
        text = (
            (email.get("subject") or "")
            + " "
            + (email.get("body") or "")
        ).lower()

        # Ignore obvious junk
        if any(word in text for word in IGNORE_KEYWORDS):
            continue

        filtered.append(email)

    return filtered