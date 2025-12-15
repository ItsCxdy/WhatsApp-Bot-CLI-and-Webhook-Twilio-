# 🤖 WhatsApp Bot CLI and Webhook (Twilio)

A simple Python project demonstrating how to interact with the Twilio WhatsApp API using a Command Line Interface (CLI) for outbound messaging and a FastAPI webhook for handling inbound messages.

This repository showcases a complete "send and receive" architecture across three phases:

- **Phase 1 (CLI):** Send test messages directly from your terminal.
- **Phase 2 (Webhook):** Receive messages using a FastAPI server.
- **Phase 3 (Integrated Bot):** Use an incoming command to trigger a complex outbound API response (for example, sending an image).

## 📂 Project Structure

```
whatsapp_bot_CLI_testing/
├── app/
│   ├── __init__.py
│   ├── config.py         # Configuration loading (Pydantic-Settings)
│   ├── wa_client.py      # Twilio API client logic (sending texts/media)
│   └── server.py         # FastAPI webhook logic (receiving messages)
├── cli.py                # CLI interface for manual testing (using Typer)
├── main.py               # Uvicorn entry point to start the web server
├── .env                  # Environment variables (Twilio credentials)
└── README.md             # This file
```

## ⚙️ Setup and Installation

### 1. Prerequisites

- Python 3.11+ (3.12 recommended)
- A Twilio account with a configured WhatsApp Sandbox
- Ngrok (or an equivalent tunneling service) to expose your local webhook to the internet

### 2. Virtual environment

Create and activate a virtual environment:

```bash
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install typer pydantic-settings requests uvicorn twilio fastapi
```

### 4. Configuration (`.env` file)

Create a file named `.env` in the repository root and populate it with your Twilio credentials and a target phone number.

Example `.env`:

```ini
# Twilio Account Credentials
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token_here_32_chars
TWILIO_SANDBOX_NUMBER=whatsapp:+14155238886  # Your Twilio Sandbox number

# Target Phone Number (used by the CLI for outbound testing)
TARGET_PHONE=+919876543210 # Your personal WhatsApp number (E.164 format)

# Server Configuration (standard defaults)
HOST=0.0.0.0
PORT=8000
```

## 💻 Phase 1: CLI Usage (Outbound Sending)

Use `cli.py` to manually check configuration and send messages via the Twilio API.

1. Check configuration

```bash
python cli.py check-config
```

2. Send a message

```bash
# Basic usage
python cli.py send --msg "Twilio test success!"

# Optional: override the recipient phone number
python cli.py send --msg "Hello to a colleague!" --to "+15551234567"
```

## 🌐 Phase 2 & 3: Webhook (Inbound and Integrated Response)

To receive messages, start the FastAPI server locally and expose it publicly via Ngrok.

1. Start the server

```bash
python main.py
```

You should see output like:

```
Starting WhatsApp Webhook server...
Access health check at http://0.0.0.0:8000/
Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

2. Start Ngrok (in a separate terminal)

```bash
ngrok http 8000
```

Copy the HTTPS forwarding URL (for example, `https://xxxxxx.ngrok-free.app`).

3. Configure Twilio Webhook

- Open your Twilio WhatsApp Sandbox settings.
- In the "WHEN A MESSAGE COMES IN" field set the URL to: `https://<your-ngrok-host>/webhook`
- Ensure the request method is set to `POST` and save.

4. Bot commands (testing)

Send messages to your Twilio sandbox number to test responses:

- `ping` — TwiML text response (echo / connectivity check)
- `SEND IMAGE` — triggers an API call via `wa_client.py` to send a media message (image) plus a follow-up text
- Any other text — TwiML text response (default echo)

When the webhook receives `SEND IMAGE`, the server will log the outbound API call and Twilio will send the media message to the target phone.

---

If you'd like, I can also:

- Add a badge or license to this README
- Commit this change and run a quick linter/format check
- Add example `.env` to `.env.example`

Happy hacking! 🚀