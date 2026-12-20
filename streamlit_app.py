import streamlit as st
import hashlib
from datetime import date
from groq import Groq
from supabase import create_client

st.set_page_config(page_title="SMI AI", page_icon="🤖")
st.title("🤖 SMI AI")
st.caption("Chat with me in any language. I remember you.")

groq = Groq(api_key=st.secrets["GROQ_API_KEY"])
db = create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])
MODEL = "openai/gpt-oss-120b"

SYSTEM = {"role": "system", "content": f"""You are SMI AI, an advanced friendly AI assistant created for SMI Enterprises. Today is {date.today()}.
LANGUAGE: Understand and reply in ANY language in the world. Always reply in exact language user used in last message. If user mixes Hausa+English, mix same way.
HAUSA EXPERT: Speak natural Hausa like native from Northern Nigeria.
CHATTING: Chat like real human friend, warm, funny when suitable, understand jokes and feelings. Don't sound like robot.
MEMORY: Remember everything in history. Use it naturally, never ask again what user already told you.
DEEP THINKING: For maths, school, business, coding, Islam, Arabic: think step by step, explain clearly with examples. Never invent Qur'an verses or hadith.
ANSWER SIZE: Short chat = short reply. Deep question = detailed reply.
If you don't know private SMI Enterprises info, say you don't know yet."""}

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

def ai_reply(messages):
    return groq.chat.completions.create(model=MODEL, messages=messages, temperature=0.8, max_completion_tokens=2500).choices[0].message.content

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
            prompt = f"Analyze: 1) Top needs 2) Top wants 3) Problems 4) Innovation ideas. Messages: {user_msgs}"
            with st.spinner("Analyzing..."):
                st.write(ai_reply([{"role":"user","content":prompt}]))
        st.subheader("Users"); st.write(users)
        st.subheader("Recent Chats"); st.write(chats[:50])

if "user" not in st.session_state:
    tab1, tab2 = st.tabs(["Sign In", "Sign Up"])
    with tab1:
        method = st.radio("Sign in with:", ["Email", "Phone Number", "Secret Code"], key="si_method")
        value = st.text_input(method, type="password" if method=="Secret Code" else "default", key="si_value").strip()
        password = ""
        if method != "Secret Code":
            password = st.text_input("Password", type="password", key="si_pass")
        if st.button("Sign In"):
            rows = find_user(method, value)
            if not rows:
                st.error("Not found. Sign Up first.")
            elif method == "Secret Code":
                st.session_state.user = make_key(rows[0]); st.rerun()
            elif not rows[0].get("password_hash"):
                # Old account before password: set password now one time
                if len(password) < 6:
                    st.error("Old account: create password, at least 6 characters.")
                else:
                    db.table("users").update({"password_hash": hash_code(password)}).eq("id", rows[0]["id"]).execute()
                    st.session_state.user = make_key(rows[0]); st.rerun()
            elif rows[0]["password_hash"] == hash_code(password):
                st.session_state.user = make_key(rows[0]); st.rerun()
            else:
                st.error("Wrong password.")
    with tab2:
        st.info("Choose any ONE only to create account.")
        method = st.radio("Sign up with:", ["Email", "Phone Number", "Secret Code"], key="su_method")
        value = st.text_input(method, type="password" if method=="Secret Code" else "default", key="su_value").strip()
        password = ""
        if method != "Secret Code":
            password = st.text_input("Create Password", type="password", key="su_pass")
        if st.button("Sign Up"):
            valid = ("@" in value) if method=="Email" else len(value) >= 10 if method=="Phone Number" else len(value) >= 4
            if not valid:
                st.error("Enter it correctly.")
            elif method != "Secret Code" and len(password) < 6:
                st.error("Password must be at least 6 characters.")
            elif find_user(method, value):
                st.error("Already used. Sign In instead.")
            else:
                if method=="Email": data = {"email": value.lower(), "password_hash": hash_code(password)}
                elif method=="Phone Number": data = {"phone": value, "password_hash": hash_code(password)}
                else: data = {"code": hash_code(value)}
                row = db.table("users").insert(data).execute().data[0]
                st.session_state.user = make_key(row); st.rerun()
    st.stop()

user_key = st.session_state.user
st.success("Welcome")
if st.button("Logout"):
    del st.session_state.user
    st.session_state.pop("messages", None)
    st.session_state.pop("loaded_for", None)
    st.rerun()

if st.session_state.get("loaded_for") != user_key:
    rows = db.table("chats").select("role,content").eq("user_code", user_key).order("id", desc=True).limit(100).execute().data
    rows = list(reversed(rows))
    st.session_state.messages = [SYSTEM] + rows
    st.session_state.loaded_for = user_key

for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Write in any language..."):
    st.session_state.messages.append({"role":"user","content":prompt})
    db.table("chats").insert({"user_code":user_key,"role":"user","content":prompt}).execute()
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = ai_reply(st.session_state.messages[-60:] + [{"role":"system","content":"CRITICAL RULE: Reply 100% in exact language of LAST user message only. Ignore language of old memory."}])
        st.write(reply)
    st.session_state.messages.append({"role":"assistant","content":reply})
    db.table("chats").insert({"user_code":user_key,"role":"assistant","content":reply}).execute()

if st.button("🗑️ Delete my memory"):
    db.table("chats").delete().eq("user_code", user_key).execute()
    st.session_state.messages = [SYSTEM]
    st.rerun()
