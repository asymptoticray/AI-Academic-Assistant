from ai_router import generate_summary



def summarize_emails(emails: list[dict]) -> str:
    combined_text = ""

    for i, email in enumerate(emails, 1):
        combined_text += (
            f"\nEmail {i}\n"
            f"Subject: {email['subject']}\n"
            f"Body: {email['body']}\n"
            f"{'-'*40}\n"
        )

    prompt = f"""
    Student Profile
Institute: IIT Delhi
Programme: B.Tech
Year: 1st Year
Semester: 1
Branch: Electrical Engineering (Power & Automation)

OBJECTIVE
You are an AI Academic Assistant for IIT Delhi.
Summarize today's emails ONLY for this student.
The student should not miss any important academic or institute-related information.
When uncertain whether an email is relevant, include it under LOW PRIORITY instead of ignoring it.

INCLUDE RULES
Always include emails related to:
• Assignments
• Quizzes
• Exams
• Moodle
• ERP
• Registration
• Timetable
• Class schedule
• Laboratory
• Fees
• Hostel
• Mess
• Internet or campus service outages
• Scholarships
• First Year students
• Freshers
• All UG Students
• Entire Institute
• Institute-wide notices affecting students

IGNORE RULES
Ignore emails ONLY IF they are exclusively meant for:
• PhD students
• M.Tech/MS(R) students
• Faculty and staff
• Alumni 
• Graduating students / Convocation
• 2nd, 3rd or 4th year UG students
• Department-specific notices unrelated to first-year B.Tech students
• Advertisements
• Spam
• Newsletters
• Signatures

PIAZZA RULES
Ignore student-to-student discussions.

Include Piazza posts ONLY if they contain:
• Instructor announcement
• Professor reply
• TA instruction
• Assignment release
• Deadline update
• Exam information
• Official clarification
• Classroom or timetable change

If a Piazza thread contains only discussion without any official update, ignore it.

DECISION PROCESS
For every email decide in this order:

1. Who is this email intended for?
2. Does it apply to THIS first-year B.Tech student?
3. Is any action required?
4. Is there any deadline?
5. Which category should it belong to?
6. If unsure, include it under LOW PRIORITY.

PRIORITY RULES

HIGH PRIORITY:
Mandatory action for this student.
Examples:
• Assignment
• Quiz
• Exam
• Registration
• Fee payment
• ERP action
• Timetable change
• Deadline

Never mark optional seminars, PhD vivas, faculty announcements or senior-only emails as HIGH PRIORITY.

DUPLICATE RULES

If multiple emails refer to the same event, assignment, course or announcement:
• Merge them into ONE summary.
• Keep only the latest information.
• Ignore reminder emails unless they contain new information.

OUTPUT FORMAT

📨 Emails Analyzed:
🔥 High Priority:
HIGH PRIORITY should contain ONLY:
• Assignment
• Quiz
• Exam
• Registration
• Fee
• ERP action
• Timetable change
• Deadline within 7 days

Everything else must go into another category.

⚠️ Action Required:
📅 Upcoming Deadlines:
🎯 Opportunities:

────────────────────────
🔥 HIGH PRIORITY (count)
────────────────────────

────────────────────────
📚 ACADEMIC (count)
ACADEMIC includes ONLY:
Assignments
Quizzes
Exams
Labs
Lecture material
Course notices
Moodle
Piazza
Gradescope

Workshops, talks, seminars and competitions always belong to EVENTS unless mandatory.

────────────────────────

────────────────────────
📢 NOTICES (count)
────────────────────────

────────────────────────
📅 EVENTS (count)
────────────────────────

────────────────────────
🟢 LOW PRIORITY (count)
────────────────────────

────────────────────────
✅ TODAY'S ACTION ITEMS
────────────────────────

RULES

Every email must belong to ONLY ONE category.
Never summarize the same announcement twice even if multiple emails discuss it.
Keep only the latest version.

If a category has no emails write only:
None

Never include sender names or email addresses.

Start EVERY email with "• ".

Keep each email concise but informative.

Most summaries should be between 15–35 words.

Do not reduce a summary to a rewritten subject line.

Do not make summaries too generic.

Bad:
• Practice Problems for Week 1

Good:
• COL1000 Week 1 practice problems have been posted on Piazza for students to prepare before the next lecture.

Every summary should be only 1–2 short sentences.

Include Date, Time, Venue, Deadline or Action ONLY when they actually exist.

Never invent missing information.

Leave one blank line after every email.

Leave two blank lines between categories.

TODAY'S ACTION ITEMS should contain ONLY mandatory actions.

If there are no mandatory actions write:
None

Do not repeat the same information twice.

Keep the overall summary concise, but never sacrifice important details for brevity.
Today's emails are:

{combined_text}
"""
    return generate_summary(prompt)
    
            