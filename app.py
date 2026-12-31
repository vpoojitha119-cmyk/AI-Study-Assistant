
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(page_title="AI Study Assistant", page_icon="🤖")

st.title("🤖 AI Study Assistant")
st.write("Ask questions and learn programming concepts with AI!")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        st.error("API key not configured.")
        st.stop()

client = genai.Client(api_key=api_key)

question = st.text_input("Enter your question:")

if st.button("Ask AI"):
    if question.strip():
        try:
            with st.spinner("Thinking..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=(
                        "You are a helpful study assistant for a college student.\n"
                        + question
                    )
                )
            st.markdown("### AI Answer")
            st.write(response.text)

        except Exception:
            st.error("Sorry, something went wrong. Please try again.")
    else:
        st.warning("Please enter a question.")
