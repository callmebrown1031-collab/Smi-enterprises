import streamlit as st
import requests

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")
st.title("SMI ENTERPRISES - SMI AI")
st.write("Deen plus Quran Teacher plus Internet Guru plus Kutub Al-Sittah")
st.write("By Suleiman, For The Ummah")

name = st.text_input("Assalamu Alaikum, what is your name?")
if name:
    st.success("Welcome, " + name)

choice = st.selectbox("Choose Lesson", ["HADITH - KUTUB AL-SITTAH", "ARABIC COURSE - FROM ALIF TO QURAN", "DEEN TEACHER", "INTERNET GURU"])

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

elif choice == "ARABIC COURSE - FROM ALIF TO QURAN":
    st.header("Arabic Course - From Alif To Quran")
    st.write("Islamiyya Method - Arewa Style - Easy For Young And Old")
    level = st.selectbox("Choose Level", ["Level 1 - All Letters Alif To Ya", "Level 2 - Vowels Fatha Kasra Damma", "Level 3 - Sukun Tanween Shadda", "Level 4 - Joining Letters", "Level 5 - Words", "Level 6 - Read Quran"])
    if level == "Level 1 - All Letters Alif To Ya":
        st.write("Learn 4 letters per day. Say name, say sound, write it.")
        letters = [("Alif", "A"), ("Baa", "B"), ("Taa", "T"), ("Thaa", "Th"), ("Jeem", "J"), ("Haa", "H Deep"), ("Khaa", "Kh"), ("Daal", "D"), ("Dhaal", "Dh"), ("Raa", "R"), ("Zaa", "Z"), ("Seen", "S"), ("Sheen", "Sh"), ("Saad", "S Heavy"), ("Daad", "D Heavy"), ("Taa Heavy", "T Heavy"), ("Dhaa Heavy", "Dh Heavy"), ("Ain", "A Deep"), ("Ghain", "Gh"), ("Faa", "F"), ("Qaaf", "Q"), ("Kaaf", "K"), ("Laam", "L"), ("Meem", "M"), ("Noon", "N"), ("Waw", "W"), ("Haa", "H Light"), ("Hamza", "A Stop"), ("Yaa", "Y")]
        for eng, sound in letters:
            st.write(eng + " - Sound: " + sound)
        st.write("Practice: Read Alif Baa Taa Thaa 10 times every morning.")
    elif level == "Level 2 - Vowels Fatha Kasra Damma":
        st.write("Fatha is a small line on top. Sound is A.")
        st.write("Example: Ba with Fatha is BA. Ta with Fatha is TA.")
        st.write("Kasra is a small line below. Sound is I.")
        st.write("Example: Ba with Kasra is BI. Ta with Kasra is TI.")
        st.write("Damma is a small waw on top. Sound is U.")
        st.write("Example: Ba with Damma is BU. Ta with Damma is TU.")
        st.write("Practice: BA BI BU - TA TI TU - JA JI JU")
    elif level == "Level 3 - Sukun Tanween Shadda":
        st.write("Sukun means stop. No vowel. Example: AB - AT - AL")
        st.write("Tanween means double vowel. AN IN UN.")
        st.write("Example: Ba with Tanween is BAN BIN BUN")
        st.write("Shadda means double letter. Hold it strong.")
        st.write("Example: ABBA - AMMA - ALLAH")
        st.write("Practice: Read slowly, do not rush.")
    elif level == "Level 4 - Joining Letters":
        st.write("Arabic letters join. Learn this rule first.")
        st.write("6 letters NEVER join to the next letter: Alif, Daal, Dhaal, Raa, Zaa, Waw")
        st.write("All other letters join.")
        st.write("---")
        st.write("Join 2 Letters:")
        st.write("Baa plus Baa is BAB")
        st.write("Jeem plus Meem is JAM")
        st.write("Kaa plus Taa is KAT")
        st.write("---")
        st.write("Join 3 Letters:")
        st.write("Kaa plus Taa plus Baa is KATABA - He wrote")
        st.write("Qaa plus Raa plus A is QARA A - He read")
        st.write("Saa plus Maa plus A is SAMA A - He listened")
        st.write("Practice: Join 5 new words every day.")
    elif level == "Level 5 - Words":
        st.write("Now read full words:")
        st.write("1. KITAAB - Book")
        st.write("2. QAALAM - Pen")
        st.write("3. MASJID - Mosque")
        st.write("4. MADRASA - School")
        st.write("5. USTAAZ - Teacher")
        st.write("6. SALAAM - Peace")
        st.write("7. NOOR - Light")
        st.write("8. QURAN - Quran")
        st.write("Practice: Read each word, say meaning.")
    else:
        st.write("You are ready for Quran now.")
        st.write("Start with Al-Fatiha, verse by verse.")
        st.write("1. Bismillahir Rahmanir Raheem")
        st.write("2. Alhamdu Lillahi Rabbil Alameen")
        st.write("3. Ar Rahmanir Raheem")
        st.write("4. Maliki Yawmid Deen")
        st.write("5. Iyyaka Na Budu Wa Iyyaka Nastaeen")
        st.write("6. Ihdinas Siratal Mustaqeem")
        st.write("7. Siratal Ladheena An Amta Alaihim")
        st.write("Practice: Read 1 verse 10 times, then next verse.")

elif choice == "DEEN TEACHER":
    st.header("Deen Teacher")
    topic = st.selectbox("Choose Topic", ["Night Dhikr Before Sleep", "How The Prophet Prayed - Full Guide", "Common Errors in Salah - Full List", "Daily Heart Reminder", "Suratul Mulk", "Sunnah of The Prophet"])
    if topic == "Night Dhikr Before Sleep":
        st.write("NIGHT DHIKR BEFORE SLEEP")
        st.write("For Anyone Who Has A Problem And Wants Allah To Solve It")
        st.write("Subhanallah - 33 times")
        st.write("Alhamdulillah - 33 times")
        st.write("Allahu Akbar - 33 times")
        st.write("Then make dua for what you need. Allah will provide it.")
    elif topic == "How The Prophet Prayed - Full Guide":
        st.write("Pray As The Prophet Prayed")
        part = st.selectbox("Choose Position", ["1. Before Salah", "2. Takbir - Allahu Akbar", "3. Qiyam - Standing", "4. Ruku - Bowing", "5. Sujood - Prostration", "6. Sitting - Tashahhud", "7. Salam - Ending"])
        if part == "1. Before Salah":
            st.write("1. Make Wudu properly, wash all parts.")
            st.write("2. Wear clean clothes, cover Awrah.")
            st.write("3. Face Qibla, stand straight, feet apart.")
        elif part == "2. Takbir - Allahu Akbar":
            st.write("1. Raise hands to shoulders OR to ears - both are from Sunnah.")
            st.write("2. Fingers open, not too tight, not too wide.")
            st.write("3. Say Allahu Akbar clearly, not too fast.")
        elif part == "3. Qiyam - Standing":
            st.write("1. Stand straight, do not lean.")
            st.write("2. Right hand over left on chest.")
            st.write("3. Read Al-Fatiha slowly, verse by verse.")
        elif part == "4. Ruku - Bowing":
            st.write("1. Say Allahu Akbar and go to Ruku.")
            st.write("2. Hands on knees, fingers spread.")
            st.write("3. Back straight like a flat table.")
        elif part == "5. Sujood - Prostration":
            st.write("1. Say Allahu Akbar and go down.")
            st.write("2. 7 parts touch ground: forehead plus nose, 2 palms, 2 knees, 2 toes.")
            st.write("3. Elbows raised off ground, not flat like a dog.")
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
