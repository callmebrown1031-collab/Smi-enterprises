import streamlit as st
import hashlib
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

def hash_code(c):
    return hashlib.sha256(c.encode()).hexdigest()

# ADMIN DASHBOARD
with st.sidebar:
    st.header("👑 Admin")
    admin = st.text_input("Admin code", type="password")
    if admin and admin == st.secrets["ADMIN_CODE"]:
        users = db.table("users").select("email,phone,created_at").execute().data
        chats = db.table("chats").select("user_code,role,content").order("id", desc=True).limit(500).execute().data
        st.metric("Total Users", len(users))
        st.metric("Total Messages", len(chats))
        if st.button("📊 Analyze Needs & Wants"):
            user_msgs = [c["content"] for c in chats if c["role"] == "user"]
            prompt = f"""Analyze these user messages to SMI AI.
Tell owner: 1) Top needs 2) Top wants 3) Problems AI failed 4) Innovation ideas to add next. Be specific with counts.
Messages: {user_msgs}"""
            with st.spinner("Analyzing..."):
                result = groq.chat.completions.create(model="openai/gpt-oss-120b",
                    messages=[{"role": "user", "content": prompt}]).choices[0].message.content
            st.write(result)
        st.subheader("Users")
        st.write(users)
        st.subheader("Recent Chats")
        st.write(chats[:50])

# SIGN UP / SIGN IN
if "user" not in st.session_state:
    tab1, tab2 = st.tabs(["Sign In", "Sign Up"])
    with tab2:
        email = st.text_input("Email", key="su_email").strip().lower()
        phone = st.text_input("Phone Number", key="su_phone").strip()
        code = st.text_input("Secret Code", type="password", key="su_code")
        if st.button("Create Account"):
            if "@" not in email or len(phone) < 10 or len(code) < 4:
                st.error("Enter correct email, phone, and code at least 4 characters.")
            else:
                try:
                    db.table("users").insert({"email": email, "phone": phone, "code": hash_code(code)}).execute()
                    st.success("Account created. Now Sign In.")
                except Exception:
                    st.error("Email or phone already used. Sign In instead.")
    with tab1:
        email = st.text_input("Email", key="si_email").strip().lower()
        phone = st.text_input("Phone Number", key="si_phone").strip()
        code = st.text_input("Secret Code", type="password", key="si_code")
        if st.button("Sign In"):
            rows = db.table("users").select("*").eq("email", email).eq("phone", phone).eq("code", hash_code(code)).execute().data
            if rows:
                st.session_state.user = f"{email}|{phone}"
                st.rerun()
            else:
                st.error("Wrong email, phone, or code.")
    st.stop()

user_key = st.session_state.user
st.success(f"Welcome {user_key.split('|')[0]}")
if st.button("Logout"):
    del st.session_state.user
    st.session_state.pop("messages", None)
    st.rerun()

if st.session_state.get("loaded_for") != user_key:
    rows = db.table("chats").select("role,content").eq("user_code", user_key).order("id").limit(100).execute().data
    st.session_state.messages = [SYSTEM] + rows
    st.session_state.loaded_for = user_key

for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Write your message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    db.table("chats").insert({"user_code": user_key, "role": "user", "content": prompt}).execute()
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = groq.chat.completions.create(model="openai/gpt-oss-120b",
                messages=st.session_state.messages).choices[0].message.content
        st.write(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    db.table("chats").insert({"user_code": user_key, "role": "assistant", "content": reply}).execute()

if st.button("🗑️ Delete my memory"):
    db.table("chats").delete().eq("user_code", user_key).execute()
    st.session_state.messages = [SYSTEM]
    st.rerun()
