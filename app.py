import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini
if not api_key:
    st.error("API key not found. Please check your .env file.")
    st.stop()

client = genai.Client(api_key=api_key)

# Page settings
st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Chatbot heading
st.title("My AI Chatbot 🤖")
st.write("Welcome! Ask me anything.")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
question = st.chat_input("Type your question here...")

if question:
    # Display user question
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    # Generate AI response
    with st.chat_message("assistant"):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=question
            )

            answer = response.text

            st.write(answer)

            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )

        except Exception as e:
            st.error(f"Error: {e}")