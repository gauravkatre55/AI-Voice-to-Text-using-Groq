from dotenv import load_dotenv
import streamlit as st
from groq import Groq
#load environment variables from .env file
load_dotenv()
client = Groq()

#streamlit page configuration
st.set_page_config(
    page_title='_Chatbot',
    page_icon="🎙️",
    layout='centered')

# Background color
st.markdown("""
    <style>
    .stApp {
        background-color: #172B4D;
    }
    </style>
    """, unsafe_allow_html=True)

st.title('🎙️ AI Voice-to-Text Converter')
st.write('Convert your voice into text using Groq Whisper AI.')

# Record audio input from the user
audio_input = st.audio_input("Record your message:")

if audio_input:

    st.audio(audio_input)

    if st.button("Convert to Text"):

        with st.spinner("Converting audio to text..."):

            try:

                # Convert audio into text using Groq Whisper
                transcription = client.audio.transcriptions.create(
                    file=(
                        audio_input.name,
                        audio_input.getvalue(),
                        audio_input.type
                    ),
                    model="whisper-large-v3-turbo",
                    response_format="text"
                )

                st.success("Audio converted into text!")

                # Display converted text
                st.subheader("Converted Text")
                st.write(transcription)

            except Exception as e:

                st.error(f"Error: {e}")
