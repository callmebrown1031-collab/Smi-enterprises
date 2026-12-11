import streamlit as st
import requests

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")
st.title("SMI ENTERPRISES - SMI AI")
st.write("Deen plus Quran Teacher plus Internet Guru plus Kutub Al-Sittah")
st.write("By Suleiman, For The Ummah")

name = st.text_input("Assalamu Alaikum, what is your name?")
if name:
    st.success("Welcome, " + name)

choice = st.selectbox("Choose Lesson", ["HADITH - KUTUB AL-SITTAH", "QURAN TEACHER", "DEEN TEACHER", "INTERNET GURU"])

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
        with st.spinner("Loading " + book):
            data = requests.get(urls[book]).json()
            st.session_state[key] = data["hadiths"]
    all_hadith = st.session_state[key]
    search = st.text_input("Search Hadith")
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
        lessons = [("Alif", "A"), ("Baa", "B"), ("Taa", "T"), ("Thaa", "Th")]
    else:
        lessons = [("Jeem", "J"), ("Haa", "H"), ("Khaa", "Kh"), ("Daal", "D")]
    for eng, sound in lessons:
        st.write(eng + " - Sound: " + sound)

elif choice == "DEEN TEACHER":
    st.header("Deen Teacher")
    topic = st.selectbox("Choose Topic", ["Common Errors in Salah - Full List", "Daily Heart Reminder", "Suratul Mulk", "Sunnah of The Prophet"])
    if topic == "Common Errors in Salah - Full List":
        st.write("30 Common Errors in Salah - Learn and Fix Them")
        errors = [
            "1. Praying without Wudu",
            "2. Rushing in Salah",
            "3. Not saying Takbeer clearly",
            "4. Not raising hands properly",
            "5. Looking around in Salah",
            "6. Not covering Awrah properly",
            "7. Praying with dirty clothes",
            "8. Not standing straight in Qiyam",
            "9. Reading too fast",
            "10. Not pausing between movements",
            "11. Not doing Ruku properly - back not straight",
            "12. Not staying in Ruku long enough",
            "13. Rushing up from Ruku",
            "14. Not saying Sami Allahu Liman Hamidah",
            "15. Not doing Sujood properly - nose not touching ground",
            "16. Rushing in Sujood",
            "17. Elbows on ground like a dog",
            "18. Not sitting properly between Sujoods",
            "19. Moving too much in Salah",
            "20. Playing with clothes or phone",
            "21. Yawning loudly without covering mouth",
            "22. Praying while food is ready and you are hungry",
            "23. Praying while needing toilet",
            "24. Not facing Qibla correctly",
            "25. Not making intention in heart",
            "26. Talking in Salah",
            "27. Laughing in Salah",
            "28. Not following Imam",
            "29. Going ahead of Imam",
            "30. Not saying Salam properly at end",
        ]
        for e in errors:
            st.write(e)
    elif topic == "Daily Heart Reminder":
        st.write("By Mufti Menk")
        st.write("1. Silence only exposes the truth.")
        st.write("2. Do not chase, do not beg, do not force connections.")
        st.write("3. If you walk away, take it as Allah clearing your path.")
    elif topic == "Suratul Mulk":
        st.write("Surah Al-Mulk - Chapter 67 - 30 Verses")
        st.write("Tabarakalladhi biyadihil Mulk")
        st.write("1. Read it every night before sleep.")
        st.write("2. It protects you from punishment of the grave.")
    else:
        st.write("1. Smile. 2. Start with Bismillah. 3. Use Miswak. 4. Eat with right hand. 5. Sleep on right side.")

else:
    st.header("Internet Guru")
    topic = st.selectbox("Choose Lesson", ["What is The Internet", "How To Stay Safe Online", "How To Make Money Online", "How To Use AI", "How To Create Content"])
    if topic == "What is The Internet":
        st.write("Internet is phones plus computers connected. You can learn, talk, sell, watch.")
    elif topic == "How To Stay Safe Online":
        st.write("1. Never share password. 2. Do not click strange links.")
    elif topic == "How To Make Money Online":
        st.write("1. Sell on WhatsApp. 2. Post on TikTok daily. 3. Teach what you know.")
    elif topic == "How To Use AI":
        st.write("Ask clear question. Example: Write a TikTok script for my business.")
    else:
        st.write("1. Pick 1 topic. 2. Make 1 video a day. 3. Talk simple. 4. Post every day.")
