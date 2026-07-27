# My AI Assistant

A simple Streamlit chatbot that uses Groq's OpenAI-compatible API to answer
student questions, built with role/task/context/constraint/output prompt
engineering.

## ⚠️ Security first

Your original notebook had a live Groq API key and ngrok auth token hardcoded
in plain text. Treat both as compromised:

1. Go to your [Groq console](https://console.groq.com/keys) and revoke/rotate the key.
2. Go to your [ngrok dashboard](https://dashboard.ngrok.com/tunnels/authtokens) and rotate the token.
3. Never commit real keys to a notebook, script, or git repo — use environment
   variables or Streamlit secrets instead (see below).

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # then fill in your real keys
```

Set your keys as environment variables before running:

```bash
export GROQ_API_KEY="your_new_key"
export NGROK_AUTH_TOKEN="your_new_token"   # only needed for the ngrok runner
```

Alternatively, for local Streamlit development, create
`.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "your_new_key"
```

## Run locally

```bash
streamlit run app.py
```

Then open the URL Streamlit prints (usually `http://localhost:8501`).

## Run with a public ngrok URL (e.g. in Colab)

```bash
python run_with_ngrok.py
```

This starts Streamlit and prints a public `https://....ngrok.io` URL you can
share.

## Features

- Chat interface with persistent history (`st.session_state`)
- Sidebar controls for role, audience, word limit, and output format
- Clear-chat button
- API key loaded from environment/secrets, never hardcoded
- Basic error handling around the API call

## Files

| File | Purpose |
|---|---|
| `app.py` | Main Streamlit app |
| `requirements.txt` | Python dependencies |
| `.env.example` | Template for required secrets |
| `run_with_ngrok.py` | Optional launcher for public tunneling (e.g. Colab) |
