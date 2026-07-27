"""
My AI Assistant — Streamlit Chatbot using Groq (OpenAI Compatible API)

Run:
python -m streamlit run app.py
"""

import os
import streamlit as st
from openai import OpenAI

# -------------------------------------------------
# Configuration
# -------------------------------------------------

MODEL_NAME = "openai/gpt-oss-20b"
BASE_URL = "https://api.groq.com/openai/v1"

st.set_page_config(
    page_title="My AI Assistant",
    page_icon="🤖",
    layout="centered",
)

# -------------------------------------------------
# Sidebar
# -------------------------------------------------

st.sidebar.title("⚙️ Settings")

role = st.sidebar.text_input(
    "Assistant Role",
    value="a helpful university tutor"
)

audience = st.sidebar.text_input(
    "Audience",
    value="first-year engineering students"
)

word_limit = st.sidebar.slider(
    "Maximum Words",
    50,
    500,
    200,
    50,
)

style = st.sidebar.selectbox(
    "Response Style",
    [
        "Markdown bullet points",
        "Short paragraph",
        "Step-by-step explanation",
    ],
)

# -------------------------------------------------
# API Key
# -------------------------------------------------

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    st.sidebar.warning("No API Key found.")
    api_key = st.sidebar.text_input(
        "Enter your Groq API Key",
        type="password",
    )

if not api_key:
    st.error(
        """
Please provide your Groq API Key.

Option 1:
Set the environment variable

GROQ_API_KEY

Option 2:
Create

.streamlit/secrets.toml

Option 3:
Paste the key in the sidebar.
"""
    )
    st.stop()

# -------------------------------------------------
# OpenAI Client
# -------------------------------------------------

client = OpenAI(
    api_key=api_key,
    base_url=BASE_URL,
)

# -------------------------------------------------
# Prompt Builder
# -------------------------------------------------

def build_prompt(question):

    prompt = f"""
Role:
You are {role}

Task:
Answer the following question.

Question:
{question}

Context:
The audience is {audience}.

Constraints:
- Keep the answer under {word_limit} words.
- Be accurate.
- Avoid unnecessary jargon.

Output:
{style}
"""

    return prompt

# -------------------------------------------------
# AI Response
# -------------------------------------------------

def get_response(question):

    prompt = build_prompt(question)

    try:

        response = client.responses.create(
            model=MODEL_NAME,
            input=prompt,
        )

        return response.output_text

    except Exception as e:

        return f"❌ Error:\n\n{e}"

# -------------------------------------------------
# Chat History
# -------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------------------------------
# Clear Chat
# -------------------------------------------------

if st.sidebar.button("🗑 Clear Chat"):

    st.session_state.messages = []

    st.rerun()

# -------------------------------------------------
# Title
# -------------------------------------------------

st.title("🤖 My First AI Chatbot")

st.caption("Powered by Groq")

# -------------------------------------------------
# Display Previous Messages
# -------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# -------------------------------------------------
# User Input
# -------------------------------------------------

question = st.chat_input("Ask me anything...")

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.chat_message("user"):

        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            answer = get_response(question)

        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )