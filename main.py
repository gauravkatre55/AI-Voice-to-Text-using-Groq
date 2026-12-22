
from dotenv import load_dotenv
import streamlit as st
from groq import Groq

# Load environment variables
load_dotenv()

client = Groq()

# Streamlit configuration
st.set_page_config(
    page_title="AI Voice Assistant",
    page_icon="🎙️",
    layout="centered"
)

# Background styling
st.markdown("""
    <style>
    .stApp {
        background-color: #172B4D;
    }
    </style>
    """, unsafe_allow_html=True)

# Application title
st.title("🎙️ AI Voice Assistant")
st.write("Speak or type your question and get an AI-generated answer.")

# Initialize session state
if "prompt" not in st.session_state:
    st.session_state.prompt = ""

if "answer" not in st.session_state:
    st.session_state.answer = ""

# Voice recording
audio_input = st.audio_input("🎤 Click to record your voice")

# Convert voice into text
if audio_input:

    with st.spinner("Converting voice into text..."):

        try:
            transcription = client.audio.transcriptions.create(
                file=(
                    audio_input.name,
                    audio_input.getvalue(),
                    audio_input.type
                ),
                model="whisper-large-v3-turbo",
                response_format="text"
            )

            st.session_state.prompt = transcription

        except Exception as e:
            st.error(f"Transcription Error: {e}")

# Text input
user_prompt = st.text_area(
    "Your Prompt",
    key="prompt",
    placeholder="Speak or type your question here...",
    height=120
)

# Send button
if st.button("🚀 Send"):

    if user_prompt.strip():

        with st.spinner("Generating AI response..."):

            try:

                response = client.chat.completions.create(
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a helpful AI assistant. Answer clearly in simple language."
                        },
                        {
                            "role": "user",
                            "content": user_prompt
                        }
                    ],
                    model="llama-3.3-70b-versatile"
                )

                st.session_state.answer = (
                    response.choices[0].message.content
                )

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please speak or enter a question.")

# Display AI response
if st.session_state.answer:

    st.subheader("🤖 AI Response")
    st.success(st.session_state.answer)
