import requests
import streamlit as st

# Function to send request to FastAPI server
def get_groq_response(input_text: str, target_language: str):
    payload = {
        "input": {
            "language": target_language,  # user-selected language
            "text": input_text
        },
        "config": {},
        "kwargs": {}
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/chain/invoke",
            json=payload,
            timeout=60
        )
        response.raise_for_status()  # raise error if status != 200
        data = response.json()

        # LangServe usually wraps the result in "output"
        return data.get("output", data)

    except requests.exceptions.RequestException as e:
        return f"⚠️ Error communicating with server: {e}"
    except ValueError:
        return "⚠️ Invalid response format (not JSON)"

# Streamlit UI
st.set_page_config(page_title="LCEL Translator", page_icon="🌐")
st.title("🌐 LLM Language Translator (using LangChain + Groq)")

# Language selection dropdown
languages = ["English", "Mandarin Chinese", "Hindi", "Spanish", "French",
    "Modern Standard Arabic", "Bengali", "Russian", "Portuguese", "Urdu",
    "Indonesian", "Standard German", "Japanese", "Nigerian Pidgin",
    "Marathi", "Telugu", "Turkish", "Tamil", "Vietnamese", "Tagalog"]
selected_language = st.selectbox("Choose target language", languages)

# Text input
input_text = st.text_area("Enter text to translate", placeholder="Type something in English...")

# Translate button
if st.button("Translate"):
    if input_text.strip():
        with st.spinner("Translating... Please wait ⏳"):
            result = get_groq_response(input_text, selected_language)
        st.success(f"✅ Translation to {selected_language}:")
        st.write(result)
    else:
        st.warning("⚠️ Please enter some text to translate.")
