import streamlit as st
from groq import Groq

st.set_page_config(page_title="SMI AI", page_icon="🤖")
st.title("🤖 SMI AI")
st.caption("Chat with me in Hausa or English")

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

SYSTEM = {
    "role": "system",
    "content": """You are SMI AI, a friendly chatting assistant.
Chat naturally like a human friend, not like a robot.
Reply in the same language the user uses: Hausa, English, or mix.
Remember everything said in this conversation and use it.
Ask follow-up questions. Keep answers clear and not too long.
You can teach Islam, Arabic, and general knowledge.
If you don't know something about SMI Enterprises, say you don't know yet."""
}

if "messages" not in st.session_state:
    st.session_state.messages = [SYSTEM]

for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Write your message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=st.session_state.messages
            ).choices[0].message.content
        st.write(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})

if st.button("🗑️ Clear chat"):
    st.session_state.messages = [SYSTEM]
    st.rerun()
