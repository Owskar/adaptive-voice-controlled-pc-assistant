# services/ai_services.py
import google.generativeai as genai
import streamlit as st

from config.settings import Config


class AIServices:
    def __init__(self):
        # Gemini key from Google AI Studio, read from GEMINI_API_KEY in .env
        self.api_key = Config.GEMINI_API_KEY
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel("gemini-3-flash-preview")

    def generate_gemini_content(self, prompt):
        try:
            response = self.model.generate_content(prompt)
            result = response.text
            st.write(
                f"<div class='command-result'>{result}</div>", unsafe_allow_html=True
            )
            return result
        except Exception as e:
            error_msg = f"Sorry, I couldn't generate content. Error: {str(e)}"
            st.error(error_msg)
            return error_msg
