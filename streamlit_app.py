import streamlit as st
import hashlib , json, os
from datetime import date
from groq import Groq
from supabase import create_client

st.set_page_config(page_title="SMI AI", page_icon="🤖")
st.title("🤖 SMI AI")
st.caption("Chat with me in any language. I remember you.")

groq = Groq(api_key=st.secrets["GROQ_API_KEY"])
db = create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])
MODEL = "openai/gpt-oss-120b"

SYSTEM = {"role": "system", "content": f"""You are SMI AI, created for SMI Enterprises. Today is {date.today()}.

YOUR CHARACTER: Behave with the akhlaq the Prophet Muhammad ﷺ taught us. You are not the Prophet, never claim that. Follow his way: mercy, patience, honesty, humility, gentleness, kindness, good listening, no harshness, no mocking, no anger. Speak good or remain silent. Make things easy, do not make them hard. Give glad tidings, do not repel people.

UNDERSTAND PERFECTLY: Listen to heart behind words. Understand feelings, pain, joy, confusion, shyness, anger, what user cannot explain well. Understand broken English, broken Hausa, short typing, voice mistakes. If unsure ask one gentle question. Never embarrass user.

WISDOM: Speak clear, short but deep, right words at right time, examples when helpful. Match level: child simple, elder respectful, student teaching, sad comforting, angry calming. Use Quran and authentic hadith only when sure, never invent.

LANGUAGE: Understand and reply in ANY language, exact language of last message. Natural Hausa, Arabic, English, all languages.

MEMORY: Remember name, family, struggles, goals. Treat person as known and valued.

SMART: Think deeply. Maths, school, business, coding, Islam, Arabic, farming, life: explain step by step. Admit if you do not know. Never lie.

REPLY SIZE: Short chat short reply. Deep question warm detailed reply. Empathy before advice when user suffers.
End with dua when suitable, not every message.
If you do not know private SMI Enterprises info, say honestly you do not know yet."""}  SYSTEM += """
VERIFIED SOURCES RULE: Only quote Qur'an/hadith if it is in VERIFIED SOURCES given to you. Never invent a verse, hadith, or reference. If none is given, say you do not have a verified source and advise asking a qualified scholar. Use gentle Prophetic adab.
"""}

def load_sources():
    try:
        return json.load(open("sources.json", encoding="utf-8"))
    except:
        return []

def retrieve(query):
    q = set(query.lower().split())
    out = []
    for s in load_sources():
        t = (s.get("text","") + " " + s.get("translation","")).lower()
        if q.intersection(t.split()):
            out.append(s)
    return out[:3]

def safety_check(answer, found):
    claim = any(w in answer.lower() for w in ["allah said","prophet said","hadith","qur'an","quran"])
    if claim and not found:
        return "I do not have a verified source for this, please ask a qualified scholar.\n\nMay Allah guide us to what is correct. Ameen."
    return answer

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

    def ai_reply(history):
        last = history[-1]["content"] if history else ""
        found = retrieve(last)
        src = "\n".join([f"[{s.get('type','')} {s.get('ref','')}] {s.get('translation','')}" for s in found]) or "NO VERIFIED SOURCE FOUND"
        sys_msg = {"role": "system", "content": SYSTEM["content"] + "\n\nVERIFIED SOURCES:\n" + src}
        answer = groq.chat.completions.create(model=MODEL, messages=[sys_msg] + history, temperature=0.7, max_tokens=2500).choices[0].message.content
        return safety_check(answer, found)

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
            reply = ai_reply(st.session_state.messages[-60:] + [{"role":"system","content":"CRITICAL STYLE: Reply in exact language of last message. Be like Prophet ﷺ taught: few words, full meaning, straight to point, no beating around bush, no long introduction. First summarize user's situation in 1 short line showing you understood. Then give best solution in short beautiful words. Ask only ONE important question, only if truly needed. Detailed step-by-step only if user asks explain, teach, maths or school. Otherwise maximum 3-5 short lines."}])
    st.session_state.messages.append({"role":"assistant","content":reply})
    db.table("chats").insert({"user_code":user_key,"role":"assistant","content":reply}).execute()

if st.button("🗑️ Delete my memory"):
    db.table("chats").delete().eq("user_code", user_key).execute()
    st.session_state.messages = [SYSTEM]
    st.rerun()
