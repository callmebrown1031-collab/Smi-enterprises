import streamlit as st
import requests

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")
st.title("SMI ENTERPRISES - SMI AI")
st.write("Deen + Quran Teacher + Internet Guru + Hadith")
st.write("By Suleiman, For The Ummah")

name = st.text_input("Assalamu Alaikum, what is your name?")
if name:
    st.success(f"Welcome, {name}!")

choice = st.selectbox("Choose Lesson...", ["HADITH - BUKHARI & MUSLIM", "QURAN TEACHER", "DEEN TEACHER", "INTERNET GURU"])

if choice == "HADITH - BUKHARI & MUSLIM":
    st.header("Sahih Hadith - All")
    book = st.selectbox("Choose Book", ["Sahih Al-Bukhari", "Sahih Muslim"])
    
    if book == "Sahih Al-Bukhari":
        url = "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-bukhari.json"
        key = "bukhari"
    else:
        url = "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-muslim.json"
        key = "muslim"

    if key not in st.session_state:
        with st.spinner(f"Loading {book}..."):
            data = requests.get(url).json()
            st.session_state[key] = data["hadiths"]
    all_hadith = st.session_state[key]

    search = st.text_input("Search Hadith... Example: prayer, patience, kindness")
    if search:
        results = [h for h in all_hadith if search.lower() in h["text"].lower()]
    else:
        results = all_hadith

    st.write(f"Found: {len(results)} Hadith in {book}")

    if "num" not in st.session_state:
        st.session_state.num = 0
    col1, col2 = st.columns(2)
    if col1.button("Previous"):
        st.session_state.num = max(0, st.session_state.num - 1)
    if col2.button("Next Hadith"):
        st.session_state.num = min(len(results)-1, st.session_state.num + 1)

    if results:
        h = results[st.session_state.num]
        st.write(f"**{book} - Hadith No: {h['hadithnumber']}**")
        st.write(h["text"])
        st.write("---")

elif choice == "QURAN TEACHER":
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
        st.write("1. Silence only exposes the truth.")
        st.write("2. I don't chase, I don't beg, I don't force connections.")
        st.write("3. If you walk away, I take it as Allah's way of clearing my path.")
    elif topic == "Suratul Mulk":
        st.write("**Surah Al-Mulk - Chapter 67 - 30 Verses**")
        st.markdown("# تَبَارَكَ الَّذِي بِيَدِهِ الْمُلْكُ")
        st.write("Tabarakalladhi biyadihil Mulk...")
        st.write("1. Read it every night before sleep.")
        st.write("2. It protects you from punishment of the grave.")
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
