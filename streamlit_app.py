import streamlit as st

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")
st.title("SMI ENTERPRISES - SMI AI")
st.write("Deen + Quran Teacher + Internet Guru")
st.write("By Suleiman, For The Ummah")

name = st.text_input("Assalamu Alaikum, what is your name?")
if name:
    st.success(f"Welcome, {name}!")

st.header("Ask SMI AI")
q = st.text_input("Ask a question... Example: What is Suratul Mulk?")
if q:
    q = q.lower()
    if "mulk" in q:
        st.write("**Answer:** Surah Al-Mulk is Chapter 67, 30 verses. Read before sleep. It protects from punishment of the grave.")
    elif "chase" in q or "silence" in q or "people" in q or "walk away" in q:
        st.write("**Answer:** Don't chase, don't beg, don't force connections. If they walk away, it is Allah clearing your path.")
    elif "pray" in q or "salah" in q:
        st.write("**Answer:** Pray slowly. Check Wudu. Look at place of Sujood. Say Allahu Akbar clearly.")
    elif "quran" in q or "alif" in q:
        st.write("**Answer:** Start with Alif ا, Baa ب, Taa ت, Thaa ث. Then Jeem ج, Haa ح, Khaa خ, Daal د.")
    elif "money" in q or "sell" in q:
        st.write("**Answer:** Sell on WhatsApp. Post 1 TikTok video daily. Teach what you know.")
    elif "safe" in q or "scam" in q:
        st.write("**Answer:** Never share password. Don't click strange links.")
    elif "sunnah" in q or "prophet" in q:
        st.write("**Answer:** Smile, start with Bismillah, use Miswak, eat with right hand.")
    else:
        st.write("**Answer:** Good question. Ask me about Mulk, Salah, Quran, Money, Safety, Sunnah, or People.")

choice = st.selectbox("Choose Lesson...", ["QURAN TEACHER", "DEEN TEACHER", "INTERNET GURU"])

if choice == "QURAN TEACHER":
    st.header("Learn Quran - See The Letters")
    day = st.selectbox("Choose Day", ["Day 1", "Day 2"])
    if day == "Day 1":
        lessons = [("Alif", "ا", "A"), ("Baa", "ب", "B"), ("Taa", "ت", "T"), ("Thaa", "ث", "Th")]
    else:
        lessons = [("Jeem", "ج", "J"), ("Haa", "ح", "H - deep"), ("Khaa", "خ", "Kh"), ("Daal", "د", "D")]
    for eng, arabic, sound in lessons:
        st.markdown(f"### {eng} - {arabic}")
        st.markdown(f"# {arabic}")
        st.write(f"Sound: {sound}")
        st.write("---")

elif choice == "DEEN TEACHER":
    st.header("Deen Teacher")
    topic = st.selectbox("Choose Topic", ["Daily Heart Reminder - Don't Chase", "Suratul Mulk", "5 Common Errors in Salah", "Sunnah of The Prophet"])
    if topic == "Daily Heart Reminder - Don't Chase":
        st.write("**By Mufti Menk**")
        st.write("'You think I care if you don't talk to me?'")
        st.write("1. Silence only exposes the truth.")
        st.write("2. I don't chase, I don't beg, I don't force connections.")
        st.write("3. If you walk away, I take it as Allah's way of clearing my path.")
        st.write("Lesson: Keep your dignity. Trust Allah. Let people go.")
    elif topic == "Suratul Mulk":
        st.write("**Surah Al-Mulk - Chapter 67 - 30 Verses**")
        st.markdown("# تَبَارَكَ الَّذِي بِيَدِهِ الْمُلْكُ")
        st.write("Tabarakalladhi biyadihil Mulk...")
        st.write("Meaning: Blessed is He in Whose Hand is the Kingdom.")
        st.write("1. Read it every night before sleep.")
        st.write("2. It protects you from punishment of the grave.")
        st.write("3. It intercedes for you on Day of Judgement.")
    elif topic == "5 Common Errors in Salah":
        st.write("1. Rushing - Pray slowly.")
        st.write("2. Not covering Awrah properly.")
        st.write("3. Looking around - Look at place of Sujood.")
        st.write("4. Not saying Takbeer properly.")
        st.write("5. Praying without Wudu.")
    else:
        st.write("1. Smile. 2. Start with Bismillah. 3. Use Miswak. 4. Eat with right hand. 5. Sleep on right side.")

else:
    st.header("Internet Guru")
    topic = st.selectbox("Choose Lesson", ["What is The Internet?", "How To Stay Safe Online", "How To Make Money Online", "How To Use AI", "How To Create Content"])
    if topic == "What is The Internet?":
        st.write("Internet = phones + computers connected. You can learn, talk, sell, watch.")
    elif topic == "How To Stay Safe Online":
        st.write("1. Never share password. 2. Don't click strange links.")
    elif topic == "How To Make Money Online":
        st.write("1. Sell on WhatsApp. 2. Post on TikTok daily. 3. Teach what you know.")
    elif topic == "How To Use AI":
        st.write("Ask clear question. Example: 'Write a TikTok script for my business.'")
    else:
        st.write("1. Pick 1 topic. 2. Make 1 video a day. 3. Talk simple. 4. Post every day.")
