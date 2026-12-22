import requests
import streamlit as st

API_URL = st.sidebar.text_input("API URL", "http://localhost:8000")

st.set_page_config(page_title="SHL Assessment Recommender", page_icon="SHL")
st.title("SHL Assessment Recommender")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Describe the role you are hiring for")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    response = requests.post(
        f"{API_URL.rstrip('/')}/chat",
        json={"messages": st.session_state.messages},
        timeout=30,
    )
    response.raise_for_status()
    payload = response.json()

    st.session_state.messages.append({"role": "assistant", "content": payload["reply"]})
    with st.chat_message("assistant"):
        st.write(payload["reply"])
        if payload["recommendations"]:
            st.table(payload["recommendations"])

