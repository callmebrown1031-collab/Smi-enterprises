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
    book = st.selectbox("Choose Book", ["Sahih Al-Bukhari", "Sahih Muslim", "Sunan Abu Dawud", "Jami At-Tirmidhi", "Sunan An-Nasa'i", "Sunan Ibn Majah"])
    
    urls = {
        "Sahih Al-Bukhari": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-bukhari.json",
        "Sahih Muslim": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-muslim.json",
        "Sunan Abu Dawud": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-abudawud.json",
        "Jami At-Tirmidhi": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-tirmidhi.json",
        "Sunan An-Nasa'i": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-nasai.json",
        "Sunan Ibn Majah": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-ibnmajah.json",
    }
    key = book.replace(" ", "_").replace("'", "")

    if key not in st.session_state:
        with st.spinner(f"Loading {book}..."):
            data = requests.get(urls[book]).json()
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
        st.write(f"**{book} - Hadith No: {h['hadithnumber']}**
