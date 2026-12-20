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

def make_key(row):
    if row.get("email"): return "email:" + row["email"]
    if row.get("phone"): return "phone:" + row["phone"]
    return "code:" + row["code"]

def find_user(method, value):
    if method == "Email":
        return db.table("users").select("*").eq("email", value.lower()).execute().data
    if method == "Phone Number":
        return db.table("users").select("*").eq("phone", value).execute().data
    return db.table("users").select("*").eq("code", hash_code(value)).execute().data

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
            prompt = f"Analyze these messages. Tell owner: 1) Top needs 2) Top wants 3) Problems AI failed 4) Innovation ideas. Be specific with counts. Messages: {user_msgs}"
            with st.spinner("Analyzing..."):
                st.write(groq.chat.completions.create(model="openai/gpt-oss-120b", messages=[{"role":"user","content":prompt}]).choices[0].message.content)
        st.subheader("Users"); st.write(users)
        st.subheader("Recent Chats"); st.write(chats[:50])

if "user" not in st.session_state:
    tab1, tab2 = st.tabs(["Sign In", "Sign Up"])
    with tab1:
        method = st.radio("Sign in with:", ["Email", "Phone Number", "Secret Code"], key="si_method")
        value = st.text_input(method, type="password" if method=="Secret Code" else "default", key="si_value").strip()
        if st.button("Sign In"):
            rows = find_user(method, value)
            if rows:
                st.session_state.user = make_key(rows[0])
                st.rerun()
            else:
                st.error("Not found. Sign Up first.")
    with tab2:
        st.info("Choose any ONE only to create account.")
        method = st.radio("Sign up with:", ["Email", "Phone Number", "Secret Code"], key="su_method")
        value = st.text_input(method, type="password" if method=="Secret Code" else "default", key="su_value").strip()
        if st.button("Sign Up"):
            valid = ("@" in value) if method=="Email" else len(value) >= 10 if method=="Phone Number" else len(value) >= 4
            if not valid:
                st.error("Enter it correctly.")
            elif find_user(method, value):
                st.error("Already used. Sign In instead.")
            else:
                data = {"email": value.lower()} if method=="Email" else {"phone": value} if method=="Phone Number" else {"code": hash_code(value)}
                row = db.table("users").insert(data).execute().data[0]
                st.session_state.user = make_key(row)
                st.rerun()
    st.stop()

user_key = st.session_state.user
st.success("Welcome")
if st.button("Logout"):
    del st.session_state.user
    st.session_state.pop("messages", None)
    st.session_state.pop("loaded_for", None)
    st.rerun()

if st.session_state.get("loaded_for") != user_key:
    rows = db.table("chats").select("role,content").eq("user_code", user_key).order("id").limit(100).execute().data
    st.session_state.messages = [SYSTEM] + rows
    st.session_state.loaded_for = user_key

for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Write your message..."):
    st.session_state.messages.append({"role":"user","content":prompt})
    db.table("chats").insert({"user_code":user_key,"role":"user","content":prompt}).execute()
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = groq.chat.completions.create(model="openai/gpt-oss-120b", messages=st.session_state.messages).choices[0].message.content
        st.write(reply)
    st.session_state.messages.append({"role":"assistant","content":reply})
    db.table("chats").insert({"user_code":user_key,"role":"assistant","content":reply}).execute()

if st.button("🗑️ Delete my memory"):
    db.table("chats").delete().eq("user_code", user_key).execute()
    st.session_state.messages = [SYSTEM]
    st.rerun()
