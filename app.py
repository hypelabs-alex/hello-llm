import streamlit as st
from google import genai

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

st.title("Hello LLM")
prompt = st.text_input("Ask something")
with st.form("ask"):
    prompt = st.text_input("Ask something")
    submitted = st.form_submit_button("Submit")
    if submitted and prompt:
        try:
            resp = client.models.generate_content(
                model="gemini-3.5-flash-lite", contents=prompt)
            st.write(resp.text)
        except Exception as e:
            st.error(f"{type(e).__name__}: {e}")
