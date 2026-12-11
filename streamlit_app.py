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
    topic = st.selectbox("Choose Topic", ["Night Dhikr Before Sleep", "How The Prophet Prayed - Full Guide", "Common Errors in Salah - Full List", "Daily Heart Reminder", "Suratul Mulk", "Sunnah of The Prophet"])
    if topic == "Night Dhikr Before Sleep":
        st.write("NIGHT DHIKR BEFORE SLEEP")
        st.write("For Anyone Who Has A Problem And Wants Allah To Solve It")
        st.write("---")
        st.write("THE DHIKR")
        st.write("Subhanallah - 33 times")
        st.write("Alhamdulillah - 33 times")
        st.write("Allahu Akbar - 33 times")
        st.write("---")
        st.write("HOW TO DO IT")
        st.write("1. Make Wudu before sleep.")
        st.write("2. Lie on your right side.")
        st.write("3. Say the Dhikr above with your heart present.")
        st.write("4. Then make dua for what you need.")
        st.write("5. Sleep with trust in Allah.")
        st.write("---")
        st.write("WHY IT WORKS")
        st.write("This Dhikr was taught by the Prophet to his daughter Fatima.")
        st.write("It brings strength, peace, and closeness to Allah.")
        st.write("Allah answers the one who remembers Him before sleep.")
    elif topic == "How The Prophet Prayed - Full Guide":
        st.write("Pray As The Prophet Prayed")
        part = st.selectbox("Choose Position", ["1. Before Salah", "2. Takbir - Allahu Akbar", "3. Qiyam - Standing", "4. Ruku - Bowing", "5. Sujood - Prostration", "6. Sitting - Tashahhud", "7. Salam - Ending"])
        if part == "1. Before Salah":
            st.write("1. Make Wudu properly, wash all parts.")
            st.write("2. Wear clean clothes, cover Awrah.")
            st.write("3. Face Qibla, stand straight, feet apart.")
            st.write("4. Make intention in your heart, do not say it loud.")
        elif part == "2. Takbir - Allahu Akbar":
            st.write("1. Raise hands to shoulders OR to ears - both are from Sunnah.")
            st.write("2. Fingers open, not too tight, not too wide.")
            st.write("3. Palms facing Qibla.")
            st.write("4. Say Allahu Akbar clearly, not too fast.")
            st.write("5. Then place right hand over left hand on chest.")
        elif part == "3. Qiyam - Standing":
            st.write("1. Stand straight, do not lean.")
            st.write("2. Right hand over left on chest.")
            st.write("3. Read Al-Fatiha slowly, verse by verse.")
        elif part == "4. Ruku - Bowing":
            st.write("1. Say Allahu Akbar and go to Ruku.")
            st.write("2. Hands on knees, fingers spread.")
            st.write("3. Back straight like a flat table.")
            st.write("4. Say Subhana Rabbiyal Adheem 3 times, slowly.")
        elif part == "5. Sujood - Prostration":
            st.write("1. Say Allahu Akbar and go down.")
            st.write("2. 7 parts touch ground: forehead plus nose, 2 palms, 2 knees, 2 toes.")
            st.write("3. Elbows raised off ground, not flat like a dog.")
            st.write("4. Say Subhana Rabbiyal Ala 3 times, slowly.")
        elif part == "6. Sitting - Tashahhud":
            st.write("1. For first Tashahhud: sit on left foot, right foot upright.")
            st.write("2. For last Tashahhud: sit on ground, left foot under right leg.")
            st.write("3. Read Attahiyyatu slowly, do not rush.")
        else:
            st.write("1. Turn head to right, say Assalamu Alaikum Wa Rahmatullah.")
            st.write("2. Turn head to left, say same.")
    elif topic == "Common Errors in Salah - Full List":
        st.write("30 Common Errors in Salah")
        st.write("1. Praying without Wudu. 2. Rushing. 3. Not saying Takbeer clearly.")
        st.write("4. Looking around. 5. Not covering Awrah. 6. Back not straight in Ruku.")
        st.write("7. Nose not touching ground in Sujood. 8. Elbows on ground. 9. Moving too much.")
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
