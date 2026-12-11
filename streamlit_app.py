import streamlit as st
import requests

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")
st.title("SMI ENTERPRISES - SMI AI")
st.write("Deen + Quran Teacher + Internet Guru + Kutub Al-Sittah")
st.write("By Suleiman, For The Ummah")

name = st.text_input("Assalamu Alaikum, what is your name?")
if name:
    st.success(f"Welcome, {name}!")

choice = st.selectbox("Choose Lesson...", ["HADITH - KUTUB AL-SITTAH", "QURAN TEACHER", "DEEN TEACHER", "INTERNET GURU"])

if choice == "HADITH - KUTUB AL-SITTAH":
    st.header("Kutub Al-Sittah - The Six Books")
    book = st.selectbox("Choose Book", ["Sahih Al-Bukhari", "Sahih Muslim", "Sunan Abu Dawud", "Jami At-Tirmidhi", "Sunan An-Nasai", "Sunan Ibn Majah"])
    
    urls = {
        "Sahih Al-Bukhari": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-bukhari.json",
        "Sahih Muslim": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-muslim.json",
        "Sunan Abu Dawud": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-abudawud.json",
        "Jami At-Tirmidhi": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-tirmidhi.json",
        "Sunan An-Nasai": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-nasai.json",
        "Sunan Ibn Majah": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-ibnmajah.json",
    }
    key = book.replace(" ", "_")

    if key not in st.session_state:
        with st.spinner("Loading " + book + "..."):
            data = requests.get(urls[book]).json()
            st.session_state[key] = data["hadiths"]
    all_hadith = st.session_state[key]

    search = st.text_input("Search Hadith... Example: prayer, patience, kindness")
    if search:
        results = [h for h in all_hadith if search.lower() in h["text"].lower()]
    else:
        results = all_hadith

    st.write("Found: " + str(len(results)) + " Hadith in " + book)

    if "num" not in st.session_state:
        st.session_state.num = 0
    col1, col2 = st.columns(2)
    if col1.button("Previous"):
        st.session_state.num = max(0, st.session_state.num - 1)
    if col2.button("Next Hadith"):
        st.session_state.num = min(len(results)-1, st.session_state.num + 1)

    if results:
        h = results[st.session_state.num]
        num = h["hadithnumber"]
        txt = h["text"]
        st.write(book + " - Hadith No: " + str(num))
        st.write(txt)
        st.write("---")

elif choice == "QURAN TEACHER":
    st.header("Learn Quran - See The Letters")
    day = st.selectbox("Choose Day", ["Day 1", "Day 2"])
    if day == "Day 1":
        lessons = [("Alif", "ا", "A"), ("Baa", "ب", "B"), ("Taa", "ت", "T"), ("Thaa", "ث", "Th")]
    else:
        lessons = [("Jeem", "ج", "J"), ("Haa", "ح", "H - deep"), ("Khaa", "خ", "Kh"), ("Daal", "د", "D")]
    for eng, arabic, sound in lessons:
        st.markdown("### " + eng + " - " + arabic)
        st.markdown("# " + arabic)
        st.write("Sound: " + sound)
        st.write("---")

elif choice == "DEEN TEACHER":
    st.header("Deen Teacher")
    topic = st.selectbox("Choose Topic", ["Daily Heart Reminder - Don't Chase", "Suratul Mulk", "5 Common Errors in Salah", "Sunnah of The Prophet"])
    if topic == "Daily Heart Reminder - Don't Chase":
        st.write("By Mufti Menk")
        st.write("1. Silence only exposes the truth.")
        st.write("2. I don't chase, I don't beg, I don't force connections.")
        st.write("3. If you walk away, I take it as Allah's way of clearing my path.")
    elif topic == "Suratul Mulk":
        st.write("Surah Al-Mulk - Chapter 67 - 30 Verses")
        st.markdown("# تَبَارَكَ الَّذِي بِيَدِهِ الْمُلْكُ")
        st.write("Tabarakalladhi biyadihil Mulk...")
        st.write("1. Read it every night
