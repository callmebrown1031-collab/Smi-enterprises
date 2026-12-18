import streamlit as st
from groq import Groq
from supabase import create_client

st.set_page_config(page_title="SMI AI", page_icon="🤖")
st.title("🤖 SMI AI")
st.caption("Chat with me in Hausa or English. I remember you.")

groq = Groq(api_key=st.secrets["GROQ_API_KEY"])
db = create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])

SYSTEM = {"role": "system", "content": """You are SMI AI, a friendly chatting assistant.
Chat naturally like a human friend. Reply in Hausa, English, or mix, same as user.
Remember everything from past chats given to you and use it.
Ask follow-up questions. Keep answers clear, not too long.
You can teach Islam, Arabic, and general knowledge.
If you don't know something about SMI Enterprises, say you don't know yet."""}

code = st.text_input("Your secret code (same code = same memory)", type="password")
if not code:
    st.info("Enter a code only you know, e.g. suleiman123. Use same code every time.")
    st.stop()

if st.session_state.get("code") != code:
    rows = db.table("chats").select("role,content").eq("user_code", code).order("id").limit(100).execute().data
    st.session_state.messages = [SYSTEM] + rows
    st.session_state.code = code

for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Write your message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    db.table("chats").insert({"user_code": code, "role": "user", "content": prompt}).execute()
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = groq.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=st.session_state.messages
            ).choices[0].message.content
        st.write(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    db.table("chats").insert({"user_code": code, "role": "assistant", "content": reply}).execute()

if st.button("🗑️ Delete my memory"):
    db.table("chats").delete().eq("user_code", code).execute()
    st.session_state.messages = [SYSTEM]
    st.rerun()
