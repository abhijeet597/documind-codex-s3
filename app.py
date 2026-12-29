"""DocuMind: a small customer-support chat page."""
import streamlit as st

from assistant import ask

st.title("DocuMind")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["text"])

question = st.chat_input("Ask about returns, delivery or products")
if question:
    st.chat_message("user").write(question)
    answer = ask(question)
    st.chat_message("assistant").write(answer)
    st.session_state.messages.append({"role": "user", "text": question})
    st.session_state.messages.append({"role": "assistant", "text": answer})
