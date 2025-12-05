import streamlit as st
import requests

WEBHOOK_URL = "https://agentonline-u29564.vm.elestio.app/webhook/47b07253-5608-4bc1-8c84-5de3bea4fb80"

if "history" not in st.session_state:
    st.session_state.history = []

st.title("Chat bot → n8n")

for msg in st.session_state.history:
    # each msg is dict like {"role":"user" or "bot", "text": ...}
    if msg["role"] == "user":
        st.markdown(f"**You:** {msg['text']}")
    else:
        st.markdown(f"**Bot:** {msg['text']}")

with st.form("chat_input", clear_on_submit=True):
    user_input = st.text_input("Your message")
    submitted = st.form_submit_button("Send")

if submitted and user_input:
    # add user to history
    st.session_state.history.append({"role": "user", "text": user_input})
    # send to n8n webhook
    try:
        r = requests.post(WEBHOOK_URL, json={"text": user_input})
        r.raise_for_status()
        data = r.json()
        # adjust depending on how your workflow returns result
        reply = data.get("reply") or data.get("response") or data
    except Exception as e:
        reply = f"❗ Error: {e}"
    st.session_state.history.append({"role": "bot", "text": reply})
    st.experimental_rerun()
