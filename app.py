import streamlit as st
from google import genai

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

MODELS = ["gemini-3.5-flash-lite", "second-model-name"]

def generate(prompt):
    last_err = None
    for m in MODELS:
        try:
            return client.models.generate_content(
                model=m, contents=prompt).text
        except Exception as e:
            last_err = e
    raise last_err

st.title("Hello LLM")
with st.form("ask"):
    prompt = st.text_input("Ask something")
    submitted = st.form_submit_button("Submit")

if submitted and prompt:
    try:
        st.write(generate(prompt))
    except Exception as e:
        st.error(f"{type(e).__name__}: {e}")
