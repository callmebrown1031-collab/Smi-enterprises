import streamlit as st
import math
st.set_page_config(
    page_title="SMI ENTERPRISES",
    page_icon="🕌",
    layout="wide"
)
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0F0F0F;
        color: white;
    }
    h1, h2, h3, p, label {
        color: white !important;
    }
    div[data-testid="stButton"] > button {
        background-color: #1E1E1E !important;
        color: white !important;
        border: 1px solid #555555 !important;
    }
    div[data-testid="stButton"] > button p {
        color: white !important;
    }
    div[data-testid="stButton"] > button:hover {
        background-color: #333333 !important;
        color: white !important;
    }
    input, textarea, select {
        background-color: #1E1E1E !important;
        color: white !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)
if "page" not in st.session_state:
    st.session_state.page = "home"
if "jobs" not in st.session_state:
    st.session_state.jobs = []
lang = st.selectbox(
    "Language",
    [
        "Hausa",
        "English",
        "Pidgin",
        "Yoruba",
        "Igbo"
    ]
)
BY = "By SMI Enterprises, Barnawa, Kaduna"
TOOLS = "Tools"
TAP = "Tap any card to open it"
BACK = "Back to Home"
WORK = "My Work Notebook"
WORKD = "Save customer jobs"
DOCTOR = "Welding Doctor"
DOCTORD = "Fix broken work"
FENCE = "Fence Calculator"
FENCED = "Count pipes and poles"
DESIGN = "Nigerian Designs"
DESIGND = "Gate and fence designs"
MAP = "Barnawa Map"
MAPD = "Places in Barnawa"
HADITH = "Hadith"
HADITHD = "Learn Hadith vividly"
ARABIC = "Arabic Course"
ARABICD = "From Alif to Quran"
DEEN = "Deen Teacher"
DEEND = "Salah and Dhikr"
INTERNET = "Internet Guru"
INTERNETD = "Make money online"
PLACES = "SMI Places"
PLACESD = "Your shop places"
if lang == "Hausa":
    BY = "Na SMI Enterprises, Barnawa, Kaduna"
    TOOLS = "Kayan Aiki"
    TAP = "Danna kowanne katin don bude shi"
    BACK = "Koma Gida"
    WORK = "Littafin Aikina"
    WORKD = "Ajiye aikin abokin ciniki"
    DOCTOR = "Likitancin Welding"
    DOCTORD = "Gyara aikin da ya karye"
    FENCE = "Kididdigar Shinge"
    FENCED = "Kida sanduna da paip"
    DESIGN = "Zane na Najeriya"
    DESIGND = "Zanen kofa da shinge"
    MAP = "Taswirar Barnawa"
    MAPD = "Wuraren da ke Barnawa"
    HADITH = "Hadisi"
    HADITHD = "Koyi Hadisi a bayyane"
    ARABIC = "Koyon Larabci"
    ARABICD = "Daga Alif zuwa Alkurani"
    DEEN = "Malam Addini"
    DEEND = "Sallah da Zikiri"
    INTERNET = "Internet Guru"
    INTERNETD = "Sami kudi a internet"
    PLACES = "Wuraren SMI"
    PLACESD = "Wuraren shagonka"
if lang == "Pidgin":
    BY = "Na SMI Enterprises, Barnawa, Kaduna"
    TOOLS = "Tools"
    TAP = "Press any card to open am"
    BACK = "Go Back Home"
    WORK = "My Work Book"
    WORKD = "Save customer work"
    DOCTOR = "Welding Doctor"
    DOCTORD = "Fix work wey spoil"
    FENCE = "Fence Calculator"
    FENCED = "Count pipe and pole"
    DESIGN = "Naija Designs"
    DESIGND = "Gate and fence design"
    MAP = "Barnawa Map"
    MAPD = "Places for Barnawa"
    HADITH = "Hadith"
    HADITHD = "Learn Hadith well well"
    ARABIC = "Arabic Course"
    ARABICD = "From Alif to Quran"
    DEEN = "Deen Teacher"
    DEEND = "Salah and Dhikr"
    INTERNET = "Internet Guru"
    INTERNETD = "Make money for internet"
    PLACES = "SMI Places"
    PLACESD = "Your shop places"
if lang == "Yoruba":
    BY = "Lati odo SMI Enterprises, Barnawa, Kaduna"
    TOOLS = "Awon Ohun Elo"
    TAP = "Te eyikeyi kaadi lati si i"
    BACK = "Pada si Ile"
    WORK = "Iwe Ise Mi"
    WORKD = "Fi ise onibara pamo"
    DOCTOR = "Dokita Welding"
    DOCTORD = "Tun ise ti o baje se"
    FENCE = "Fence Calculator"
    FENCED = "Ka awon opo ati paipu"
    DESIGN = "Apere Naijiria"
    DESIGND = "Apere enu ona ati odi"
    MAP = "Maapu Barnawa"
    MAPD = "Awon ibi ni Barnawa"
    HADITH = "Hadith"
    HADITHD = "Ko Hadith ni kedere"
    ARABIC = "Eko Larubawa"
    ARABICD = "Lati Alif si Kurani"
    DEEN = "Malamu Esin"
    DEEND = "Adura ati Zikiri"
    INTERNET = "Internet Guru"
    INTERNETD = "Ri owo lori internet"
    PLACES = "Ibi SMI"
    PLACESD = "Awon ibi ile ise re"
if lang == "Igbo":
    BY = "Site na SMI Enterprises, Barnawa, Kaduna"
    TOOLS = "Ngwaoru"
    TAP = "Pia kaadi obula ka imepe ya"
    BACK = "Laghachi n Ulo"
    WORK = "Akwukwo Oru M"
    WORKD = "Chekwaa oru onye ahia"
    DOCTOR = "Dokita Welding"
    DOCTORD = "Dozie oru mebiri emebi"
    FENCE = "Fence Calculator"
    FENCED = "Guo osisi na paipu"
    DESIGN = "Nhazi Naijiria"
    DESIGND = "Nhazi onu uzo na ngere"
    MAP = "Map Barnawa"
    MAPD = "Ebe ndi di na Barnawa"
    HADITH = "Hadith"
    HADITHD = "Muta Hadith nke oma"
    ARABIC = "Nkuzi Arabic"
    ARABICD = "Site na Alif ruo Quran"
    DEEN = "Onye Nkuzi Okpukpe"
    DEEND = "Ekpere na Zikiri"
    INTERNET = "Internet Guru"
    INTERNETD = "Nweta ego na internet"
    PLACES = "Ebe SMI"
    PLACESD = "Ebe ulo ahia gi"
def go_home():
    if st.button("Back - " + BACK):
        st.session_state.page = "home"
        st.rerun()
if st.session_state.page == "home":
    st.markdown("# SMI ENTERPRISES")
    st.write(BY)
    st.markdown("### " + TOOLS)
    st.write(TAP)
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🗒️\n" + WORK + "\n" + WORKD):
            st.session_state.page = "work"
            st.rerun()
    with c2:
        if st.button("🔧\n" + DOCTOR + "\n" + DOCTORD):
            st.session_state.page = "doctor"
            st.rerun()
    c1, c2 = st.columns(2)
    with c1:
        if st.button("📏\n" + FENCE + "\n" + FENCED):
            st.session_state.page = "fence"
            st.rerun()
    with c2:
        if st.button("🎨\n" + DESIGN + "\n" + DESIGND):
            st.session_state.page = "design"
            st.rerun()
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🗺️\n" + MAP + "\n" + MAPD):
            st.session_state.page = "map"
            st.rerun()
    with c2:
        if st.button("🕌\n" + HADITH + "\n" + HADITHD):
            st.session_state.page = "hadith"
            st.rerun()
    c1, c2 = st.columns(2)
    with c1:
        if st.button("📖\n" + ARABIC + "\n" + ARABICD):
            st.session_state.page = "arabic"
            st.rerun()
    with c2:
        if st.button("🤲\n" + DEEN + "\n" + DEEND):
            st.session_state.page = "deen"
            st.rerun()
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🌐\n" + INTERNET + "\n" + INTERNETD):
            st.session_state.page = "internet"
            st.rerun()
    with c2:
        if st.button("📍\n" + PLACES + "\n" + PLACESD):
            st.session_state.page = "places"
            st.rerun()
elif st.session_state.page == "work":
    go_home()
    st.markdown("# 🗒️ " + WORK)
    customer = st.text_input("Customer Name")
    phone = st.text_input("Customer Phone")
    job_type = st.selectbox(
        "Work",
        [
            "Door",
            "Gate",
            "Fence",
            "Square Box",
            "Window"
        ]
    )
    voice = st.file_uploader(
        "Voice Note",
        type=[
            "mp3",
            "wav",
            "ogg",
            "m4a"
        ]
    )
    if voice:
        st.audio(voice)
    length = st.number_input(
        "Length in Feet",
        min_value=1.0,
        value=7.0
    )
    width = st.number_input(
        "Width in Feet",
        min_value=1.0,
        value=4.0
    )
    height = st.number_input(
        "Height in Feet",
        min_value=1.0,
        value=5.0
    )
    view = st.selectbox(
        "View",
        [
            "FRONT VIEW Only",
            "SIDE VIEW Only",
            "BOTH VIEWS"
        ]
    )
    if view == "FRONT VIEW Only":
        photo = st.file_uploader(
            "Upload FRONT VIEW",
            type=[
                "jpg",
                "png",
                "jpeg"
            ],
            key="f"
        )
        if photo:
            st.image(photo)
    elif view == "SIDE VIEW Only":
        photo = st.file_uploader(
            "Upload SIDE VIEW",
            type=[
                "jpg",
                "png",
                "jpeg"
            ],
            key="s"
        )
        if photo:
            st.image(photo)
    else:
        col1, col2 = st.columns(2)
        with col1:
            p1 = st.file_uploader(
                "Upload FRONT",
                type=[
                    "jpg",
                    "png",
                    "jpeg"
                ],
                key="f2"
            )
            if p1:
                st.image(p1)
        with col2:
            p2 = st.file_uploader(
                "Upload SIDE",
                type=[
                    "jpg",
                    "png",
                    "jpeg"
                ],
                key="s2"
            )
            if p2:
                st.image(p2)
    note = st.text_area("Note")
    if st.button("Save This Job"):
        if customer:
            st.session_state.jobs.append(customer)
            st.success("Saved")
    for j in st.session_state.jobs:
        st.write(j)
elif st.session_state.page == "doctor":
    go_home()
    st.markdown("# 🔧 " + DOCTOR)
    problem = st.selectbox(
        "Problem",
        [
            "Door hinge loose",
            "Gate bending",
            "Joint cracked",
            "Rust"
        ]
    )
    photo = st.file_uploader(
        "Upload Picture",
        type=[
            "jpg",
            "png",
            "jpeg"
        ]
    )
    if photo:
        st.image(photo)
    if st.button("Diagnose"):
        st.write("Fix: Grind clean, weld slowly, 2 passes.")
elif st.session_state.page == "fence":
    go_home()
    st.markdown("# 📏 " + FENCE)
    length_ft = st.number_input(
        "Length of Fence in Feet",
        min_value=10,
        value=100
    )
    poles = math.ceil(length_ft / 10) + 1
    st.write("Poles needed:")
    st.write(poles)
    st.write("Total Pipes:")
    st.write(poles + math.ceil(length_ft * 2 / 20))
elif st.session_state.page == "design":
    go_home()
    st.markdown("# 🎨 " + DESIGN)
    d = st.selectbox(
        "Design",
        [
            "Simple Gate",
            "Fence Design",
            "Window Protector",
            "Door Design"
        ]
    )
    if d == "Simple Gate":
        st.write("Black plus Gold, strong hinges, easy to open.")
    elif d == "Fence Design":
        st.write("1 inch pipe top, 1.5 inch pole, diamond in middle.")
    elif d == "Window Protector":
        st.write("Straight bars, small space, flower in middle.")
    else:
        st.write("Solid door, small design on top, 1.5 inch frame.")
elif st.session_state.page == "map":
    go_home()
    st.markdown("# 🗺️ " + MAP)
    area = st.selectbox(
        "Barnawa Area",
        [
            "Barnawa Low Cost",
            "Barnawa New Extension",
            "Barnawa Market Area",
            "Barnawa GRA",
            "Barnawa High Cost"
        ]
    )
    st.write(area)
    st.write("Barnawa Modern Market - Open 7am to 7pm")
    st.write("Barnawa Central Mosque")
    st.write("Barnawa Low Cost Primary School")
    new_place = st.text_input("Add New Barnawa Place")
    if new_place:
        st.write("Saved: " + new_place)
elif st.session_state.page == "hadith":
    go_home()
    st.markdown("# 🕌 " + HADITH)
    st.write("Kutub Al-Sittah - 6 Books")
    st.write("English plus Arabic plus Vivid Explanation")
    book = st.selectbox(
        "Choose Book",
        [
            "Sahih Al-Bukhari",
            "Sahih Muslim",
            "Sunan Abu Dawud",
            "Jami At-Tirmidhi",
            "Sunan An-Nasai",
            "Sunan Ibn Majah"
        ]
    )
    st.write("Book: " + book)
    st.write("---")
    st.subheader("1. Search By Hadith Number")
    hadith_number = st.text_input("Hadith Number")
    search_btn = st.button("Search Hadith")
    if search_btn:
        if hadith_number == "1":
            st.success("Found")
            st.write("Hadith: Actions are by intentions.")
        elif hadith_number == "2":
            st.success("Found")
            st.write("Hadith: Islam is built on five.")
        elif hadith_number == "7":
            st.success("Found")
            st.write("Hadith: Best of you learns Quran and teaches it.")
        elif hadith_number == "10":
            st.success("Found")
            st.write("Hadith: Love for your brother what you love for yourself.")
        elif hadith_number == "100":
            st.success("Found")
            st.write("Hadith: Purity is half of faith.")
        else:
            st.write("Not yet in app. Tell me, I will add it.")
    st.write("---")
    st.subheader("2. Ask a Question")
    st.write("Answer Like The Prophet")
    q = st.text_input("Your Hadith question")
    ask_btn = st.button("Ask - Get Answer")
    if ask_btn and q:
        qq = q.lower()
        if "mother" in qq:
            answer = "Your mother, then your mother, then your mother, then your father."
            source = "Sahih Al-Bukhari, Sahih Muslim"
            explain = "Mother suffered most, so she deserves most kindness."
        elif "father" in qq:
            answer = "Your mother, then your mother, then your mother, then your father."
            source = "Sahih Al-Bukhari, Sahih Muslim"
            explain = "Mother suffered most, father is next."
        elif "anger" in qq:
            answer = "Do not become angry. Do not become angry."
            source = "Sahih Al-Bukhari"
            explain = "Anger makes you say what you will regret."
        elif "best" in qq:
            answer = "Prayer on its time, then kindness to parents."
            source = "Sahih Al-Bukhari"
            explain = "Best deed is simple: Pray on time, be good to parents."
        elif "neighbour" in qq:
            answer = "Jibril kept advising me about neighbour until I thought he would make him an heir."
            source = "Sahih Al-Bukhari"
            explain = "Neighbour is almost like family. Do not harm him."
        elif "money" in qq:
            answer = "True richness is richness of the soul."
            source = "Sahih Al-Bukhari"
            explain = "Rich is not big shop. Rich is content heart."
        elif "forgive" in qq:
            answer = "Be merciful to those on earth, and the One in heaven will be merciful to you."
            source = "Sunan Abu Dawud"
            explain = "If you forgive people, Allah will forgive you."
        elif "prayer" in qq:
            answer = "Prayer is the pillar of religion."
            source = "Sunan Abu Dawud"
            explain = "Salah is pole holding Deen."
        elif "knowledge" in qq:
            answer = "Seeking knowledge is obligatory on every Muslim."
            source = "Sunan Ibn Majah"
            explain = "Learning is duty for everyone."
        elif "intention" in qq:
            answer = "Actions are by intentions."
            source = "Sahih Al-Bukhari No 1"
            explain = "Allah rewards based on WHY you did it."
        elif "love" in qq:
            answer = "None of you believes until he loves for his brother."
            source = "Sahih Muslim No 10"
            explain = "Want good for others like you want for yourself."
        else:
            answer = "Best of you is one with best character."
            source = "Sahih Al-Bukhari"
            explain = "Be honest, kind, do not cheat."
        st.success("Answer in the way of the Prophet")
        st.write("Hadith: " + answer)
        st.write("Source: " + source)
        st.write("Clear Explanation: " + explain)
    st.write("---")
    st.subheader("3. Explain This Part Vividly")
    st.write("Type the confusing word here.")
    st.write("Example: intention, pillar, heir, mercy, soul")
    confusing = st.text_input("Which part confuses you?")
    explain_btn = st.button("Explain Vividly For Me")
    if explain_btn and confusing:
        cc = confusing.lower()
        st.write("You asked about: " + confusing)
        if "intention" in cc:
            st.write("VIVID - Intention")
            st.write("Intention is like ENGINE of a car.")
            st.write("People see car body, that is action.")
            st.write("People do not see engine, that is intention.")
            st.write("Before work, say: Ya Allah, I do this for You.")
        elif "pillar" in cc:
            st.write("VIVID - Pillar")
            st.write("Pillar is like iron pole holding fence roof.")
            st.write("If you remove pole, roof falls.")
            st.write("Salah is pillar of Deen.")
            st.write("Do not let work remove your pillar.")
        elif "heir" in cc:
            st.write("VIVID - Heir and Neighbour")
            st.write("Heir gets your property when you die.")
            st.write("Like your son gets your shop.")
            st.write("Treat neighbour well, greet him.")
        elif "soul" in cc:
            st.write("VIVID - Richness of Soul")
            st.write("Man 1 has 3 shops, 2 cars, but never happy.")
            st.write("Man 2 has small shop, but says Alhamdulillah.")
            st.write("Man 2 is rich, his soul is rich.")
        elif "mercy" in cc:
            st.write("VIVID - Mercy")
            st.write("Mercy is like mother hugs you, not beats you.")
            st.write("If you forgive people, Allah will forgive you.")
            st.write("Today: Forgive one person.")
        elif "anger" in cc:
            st.write("VIVID - Anger")
            st.write("Anger is like fire in your chest.")
            st.write("When angry, keep quiet, sit down, drink water.")
            st.write("Make wudu.")
        elif "brother" in cc:
            st.write("VIVID - Love For Your Brother")
            st.write("Imagine you have one sweet meat.")
            st.write("You love it. You want to eat it alone.")
            st.write("Islam says: Want same good for your brother.")
        elif "purity" in cc:
            st.write("VIVID - Purity")
            st.write("Purity is cleanliness.")
            st.write("Body, clothes, shop, heart.")
            st.write("Before Salah, make fresh wudu.")
        else:
            st.write("Try one of these:")
            st.write("intention, pillar, heir, soul, mercy, anger")
elif st.session_state.page == "arabic":
    go_home()
    st.markdown("# 📖 " + ARABIC)
    st.write("From Alif To Quran - For Your Sisters Too")
    st.write("Lesson 1: Alif, Ba, Ta")
    st.write("ALIF - BA - TA - THA - JEEM")
    st.write("WALAD - A Boy")
    st.write("QITT - A Cat")
    st.write("BAAB - Door")
    st.write("KITAAB - Book")
    st.write("Lesson 2: How to join letters")
    st.write("Lesson 3: Short Surahs")
elif st.session_state.page == "deen":
    go_home()
    st.markdown("# 🤲 " + DEEN)
    st.write("1. Salah - 5 Daily Prayers")
    st.write("2. Night Dhikr - Before Sleep")
    st.write("3. Suratul Mulk - Read Every Night")
    st.write("4. Fasting - Monday and Thursday")
    st.write("5. Good Character - Respect Parents")
    dhikr = st.selectbox(
        "Dhikr",
        [
            "SubhanAllah 33",
            "Alhamdulillah 33",
            "Allahu Akbar 33",
            "Astaghfirullah",
            "Ayatul Kursi"
        ]
    )
    st.write("You chose: " + dhikr)
elif st.session_state.page == "internet":
    go_home()
    st.markdown("# 🌐 " + INTERNET)
    st.write("1. Sell your welding on WhatsApp and Facebook")
    st.write("2. Show your designs, people will call you")
    st.write("3. Learn free skills: CapCut, Canva")
    st.write("4. Never pay for fake money doubling")
elif st.session_state.page == "places":
    go_home()
    st.markdown("# 📍 " + PLACES)
    st.write("SMI Places - Barnawa And Kaduna")
    place = st.text_input("Name of Place")
    if place:
        st.write("Saved: " + place)
from groq import Groq

st.header("Ask SMI AI")
question = st.text_input("Ask anything:")

if st.button("Ask"):
    if question:
        client = Groq(api_key=st.secrets["GROQ_API_KEY"])
        answer = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are SMI AI, a helpful assistant. Answer simply and clearly."},
                {"role": "user", "content": question}
            ]
        )
        st.write(answer.choices[0].message.content)
