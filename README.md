# AI Academic Assistant

An AI-powered email assistant designed to help students manage academic emails efficiently. It fetches recent emails, filters relevant academic information, generates concise summaries using AI models, and delivers the summary directly to the user's email.

## Features

- **Automated Email Fetching:** Fetches recent emails using IMAP.
- **Smart Email Filtering:** Filters emails to focus on relevant academic information.
- **AI-Powered Summarization:** Generates summaries using Google Gemini and Groq.
- **Email Delivery:** Sends the generated daily summary directly to the user's inbox.
- **Environment-Based Configuration:** Keeps credentials and API keys outside the source code.

## Project Workflow

1. Loads credentials and API keys from environment variables.
2. Connects to the email server and fetches recent emails.
3. Filters irrelevant emails.
4. Generates a summary using the configured AI provider.
5. Formats and sends the summary through email.

## Project Structure

```text
AI-Academic-Assistant/
│
├── main.py
├── fetch_emails.py
├── filter_emails.py
├── summarize_emails.py
├── ai_router.py
├── ai_summary.py
├── gemini_client.py
├── groq_client.py
├── send_email.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.9 or later
- Valid IIT Delhi Kerberos credentials
- Access to the required IIT Delhi email servers
- Gemini and/or Groq API keys

## Installation

Clone the repository:

```bash
git clone https://github.com/asymptoticray/AI-Academic-Assistant.git
cd AI-Academic-Assistant
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root directory using `.env.example` as a template.

Add your credentials:

```env
KERBEROS_ID=your_kerberos_id
KERBEROS_PASS=your_kerberos_password
GEMINI_API_KEY=your_gemini_api_key
GROQ_API_KEY=your_groq_api_key
```

Never share or commit your actual `.env` file or API keys.

## Usage

Run the application:

```bash
python main.py
```

The assistant will fetch recent emails, filter them, generate an AI-powered summary, and send it to your email.

## Important Notes

- This project currently uses IIT Delhi email infrastructure.
- Running it requires valid credentials and access to the relevant email servers.
- AI summarization requires valid API credentials for the configured provider.
- The project may require configuration changes to work with email systems other than IIT Delhi's.

## Future Improvements

- Automated scheduling of daily summaries.
- Calendar integration.
- Improved email categorization.
- Support for additional email providers.

## Author

**Sachin Kumar**

GitHub: [@asymptoticray](https://github.com/asymptoticray)