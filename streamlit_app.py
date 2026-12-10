import streamlit as st

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")
st.title("SMI ENTERPRISES - SMI AI")
st.write("Deen + Quran Teacher + Internet Guru")
st.write("By Suleiman, For The Ummah")

name = st.text_input("Assalamu Alaikum, what is your name?")
if name:
    st.success(f"Welcome, {name}!")

# ASK SMI - Step 1
st.header("Ask SMI AI")
q = st.text_input("Ask a question... Example: How do I pray? How to make money?")
if q:
    q = q.lower()
    if "pray" in q or "salah" in q or "wudu" in q:
        st.write("**Answer:** Pray slowly. Check Wudu. Look at place of Sujood. Say Allahu Akbar clearly. Don't rush.")
    elif "quran" in q or "alif" in q or "letter" in q:
        st.write("**Answer:** Start with Alif ا, Baa ب, Taa ت, Thaa ث. Then Jeem ج, Haa ح, Khaa خ, Daal د. Practice 5 times daily.")
    elif "money" in q or "sell" in q or "business" in q:
        st.write("**Answer:** Sell on WhatsApp. Post 1 TikTok video daily. Teach what you know. Consistency beats talent.")
    elif "safe" in q or "scam" in q or "password" in q:
        st.write("**Answer:** Never share password. Don't click strange links. Use strong password.")
    elif "sunnah" in q or "prophet" in q:
        st.write("**Answer:** Smile, start with Bismillah, use Miswak, eat with right hand, sleep on right side.")
    elif "internet" in q:
        st.write("**Answer:** Internet = phones + computers connected. You can learn, talk, sell, watch.")
    elif "ai" in q:
        st.write("**Answer:** Ask clear question. Example: 'Write a TikTok script for my business.'")
    else:
        st.write("**Answer:** Good question. I am still learning. For now, ask me about Salah, Quran, Money, Safety, Sunnah, or Internet. I will know more soon, Insha'Allah.")

choice = st.selectbox("Choose Lesson...", ["QURAN TEACHER", "DEEN TEACHER", "INTERNET GURU"])

if choice == "QURAN TEACHER":
    st.header("Learn Quran - See The Letters")
    day = st.selectbox("Choose Day", ["Day 1", "Day 2"])
    if day == "Day 1":
        lessons = [("Alif", "ا", "A"), ("Baa", "ب", "B"), ("Taa", "ت", "T"), ("Thaa", "ث", "Th - like Think")]
    else:
        lessons = [("Jeem", "ج", "J"), ("Haa", "ح", "H - deep"), ("Khaa", "خ", "Kh"), ("Daal", "د", "D")]
    for eng, arabic, sound in lessons:
        st.markdown(f"### {eng} - {arabic}")
        st.markdown(f"# {arabic}")
        st.write(f"Sound: {sound}")
        st.write("---")

elif choice == "DEEN TEACHER":
    st.header("Deen Teacher")
    topic = st.selectbox("Choose Topic", ["5 Common Errors in Salah", "Sunnah of The Prophet"])
    if topic == "5 Common Errors in Salah":
        st.write("1. Rushing - Pray slowly.")
        st.write("2. Not covering Awrah properly.")
        st.write("3. Looking around - Look at place of Sujood.")
        st.write("4. Not saying Takbeer properly.")
        st.write("5. Praying without Wudu.")
    else:
        st.write("1. Smile. 2. Start with Bismillah. 3. Use Miswak. 4. Eat with right hand. 5. Sleep on right side.")

else:
    st.header("Internet Guru - Beginner Lessons")
    topic = st.selectbox("Choose Lesson", ["What is The Internet?", "How To Stay Safe Online", "How To Make Money Online", "How To Use AI", "How To Create Content"])
    if topic == "What is The Internet?":
        st.write("Internet = phones + computers connected together. You can learn, talk, sell, watch.")
    elif topic == "How To Stay Safe Online":
        st.write("1. Never share your password. 2. Don't click strange links. 3. Use strong password.")
    elif topic == "How To Make Money Online":
        st.write("1. Sell on WhatsApp. 2. Post on TikTok daily. 3. Teach what you know.")
    elif topic == "How To Use AI":
        st.write("Ask clear question. Example: 'Write a TikTok script for my business.'")
    else:
        st.write("1. Pick 1 topic. 2. Make 1 video a day. 3. Talk simple. 4. Post every day.")
