"""
Launch app.py with Streamlit and expose it publicly via ngrok.

Usage:
    export GROQ_API_KEY="your_key_here"
    export NGROK_AUTH_TOKEN="your_ngrok_token_here"
    python run_with_ngrok.py
"""

import os
import subprocess
import time
from pyngrok import ngrok

NGROK_AUTH_TOKEN = os.environ.get("NGROK_AUTH_TOKEN")

if not NGROK_AUTH_TOKEN:
    raise SystemExit(
        "Set the NGROK_AUTH_TOKEN environment variable before running this script."
    )

ngrok.set_auth_token(NGROK_AUTH_TOKEN)

# Start Streamlit in the background
process = subprocess.Popen(["streamlit", "run", "app.py", "--server.port", "8501"])
time.sleep(3)  # give Streamlit a moment to boot

public_url = ngrok.connect(8501)
print(f"🌐 Your app is live at: {public_url}")

try:
    process.wait()
except KeyboardInterrupt:
    print("Shutting down...")
    ngrok.disconnect(public_url)
    process.terminate()
