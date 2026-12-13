import streamlit as st
import math

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌", layout="wide")

# ADVANCED DARK THEME LIKE YOUR PICTURE
st.markdown("""
<style>
.stApp { background-color: #0F0F0F; color: white; }
h1, h2, h3, p, label { color: white !important; }
div[data-testid="stButton"] > button {
    background-color: #1E1E1E;
    color: white;
    border: none;
    border-radius: 20px;
    height: 170px;
    width: 100%;
    font-size: 16px;
    text-align: left;
    padding: 15px;
    white-space: pre-wrap;
}
div[data-testid="stButton"] > button:hover {
    background-color: #2D2D2D;
    border: 1px solid #FFD700;
}
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "home"
if "jobs" not in st.session_state:
    st.session_state.jobs = []

def go_home():
    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"
        st.rerun()

# HOME PAGE - ICON GRID
if st.session_state.page == "home":
    st.markdown("# SMI ENTERPRISES")
    st.write("By Suleiman, Barnawa, Kaduna")
    lang = st.selectbox("Language", ["Hausa", "English", "Pidgin", "Yoruba", "Igbo"])
    st.session_state.lang = lang
    st.markdown("### Tools")
    st.write("Tap any card to open it")

    # ROW 1
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🗒️\n\nMy Work Notebook\nSave customer jobs"):
            st.session_state.page = "work"
            st.rerun()
    with c2:
        if st.button("🔧\n\nWelding Doctor\nFix broken work"):
            st.session_state.page = "doctor"
            st.rerun()
    # ROW 2
    c1, c2 = st.columns(2)
    with c1:
        if st.button("📏\n\nFence Calculator\nCount pipes and poles"):
            st.session_state.page = "fence"
            st.rerun()
    with c2:
        if st.button("🎨\n\nNigerian Designs\nGate and fence designs"):
            st.session_state.page = "design"
            st.rerun()
    # ROW 3
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🗺️\n\nBarnawa Map\nPlaces in Barnawa"):
            st.session_state.page = "map"
            st.rerun()
    with c2:
        if st.button("🕌\n\nHadith\nLearn Hadith vividly"):
            st.session_state.page = "hadith"
            st.rerun()
    # ROW 4
    c1, c2 = st.columns(2)
    with c1:
        if st.button("📖\n\nArabic Course\nAlif to Quran"):
            st.session_state.page = "arabic"
            st.rerun()
    with c2:
        if st.button("🤲\n\nDeen Teacher\nSalah and Dhikr"):
            st.session_state.page = "deen"
            st.rerun()
    # ROW 5
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🌐\n\nInternet Guru\nMake money online"):
            st.session_state.page = "internet"
            st.rerun()
    with c2:
        if st.button("📍\n\nSMI Places\nYour shop places"):
            st.session_state.page = "places"
            st.rerun()

# 1 WORK NOTEBOOK
elif st.session_state.page == "work":
    go_home()
    st.markdown("# 🗒️ My Work Notebook")
    customer = st.text_input("Customer Name")
    phone = st.text_input("Customer Phone")
    job_type = st.selectbox("Work", ["Door", "Gate", "Fence", "Square Box", "Window"])
    voice = st.file_uploader("Voice Note", type=["mp3", "wav", "ogg", "m4a"])
    if voice:
        st.audio(voice)
    length = st.number_input("Length in Feet", min_value=1.0, value=7.0)
    width = st.number_input("Width in Feet", min_value=1.0, value=4.0)
    height = st.number_input("Height in Feet", min_value=1.0, value=5.0)
    view = st.selectbox("View", ["FRONT VIEW Only", "SIDE VIEW Only", "BOTH VIEWS"])
    if view == "FRONT VIEW Only":
        photo = st.file_uploader("Upload FRONT VIEW", type=["jpg", "png", "jpeg"], key="f")
        if photo:
            st.image(photo)
    elif view == "SIDE VIEW Only":
        photo = st.file_uploader("Upload SIDE VIEW", type=["jpg", "png", "jpeg"], key="s")
        if photo:
            st.image(photo)
    else:
        col1, col2 = st.columns(2)
        with col1:
            p1 = st.file_uploader("Upload FRONT", type=["jpg", "png", "jpeg"], key="f2")
            if p1:
                st.image(p1)
        with col2:
            p2 = st.file_uploader("Upload SIDE", type=["jpg", "png", "jpeg"], key="s2")
            if p2:
                st.image(p2)
    note = st.text_area("Note")
    if st.button("Save This Job"):
        if customer:
            st.session_state.jobs.append(customer)
            st.success("Saved")
    for j in st.session_state.jobs:
        st.write(j)

# 2 WELDING DOCTOR
elif st.session_state.page == "doctor":
    go_home()
    st.markdown("# 🔧 Welding Doctor")
    problem = st.selectbox("Problem", ["Door hinge loose", "Gate bending", "Joint cracked", "Rust"])
    photo = st.file_uploader("Upload Picture of Broken Place", type=["jpg", "png", "jpeg"])
    if photo:
        st.image(photo)
    if st.button("Diagnose"):
        st.write("Fix: Grind clean, weld slowly, 2 passes. Electrode 2-3 pieces.")

# 3 FENCE CALCULATOR
elif st.session_state.page == "fence":
    go_home()
    st.markdown("# 📏 Fence Calculator")
    length_ft = st.number_input("Length of Fence in Feet", min_value=10, value=100)
    poles = math.ceil(length_ft / 10) + 1
    st.write("Poles needed:")
    st.write(poles)
    st.write("Total Pipes:")
    st.write(poles + math.ceil(length_ft * 2 / 20))

# 4 DESIGNS
elif st.session_state.page == "design":
    go_home()
    st.markdown("# 🎨 Nigerian Designs")
    d = st.selectbox("Design", ["Simple Gate", "Fence Design", "Window Protector", "Door Design"])
    if d == "Simple Gate":
        st.write("Black plus Gold, strong hinges, easy to open.")
    elif d == "Fence Design":
        st.write("1 inch pipe top, 1.5 inch pole, diamond in middle.")
    elif d == "Window Protector":
        st.write("Straight bars, small space, flower in middle.")
    else:
        st.write("Solid door, small design on top, 1.5 inch frame.")

# 5 MAP
elif st.session_state.page == "map":
    go_home()
    st.markdown("# 🗺️ Barnawa Map")
    area = st.selectbox("Barnawa Area", ["Barnawa Low Cost", "Barnawa New Extension", "Barnawa Market Area", "Barnawa GRA", "Barnawa High Cost"])
    st.write(area)
    st.write("Barnawa Modern Market - Open 7am to 7pm")
    st.write("Barnawa Central Mosque")
    st.write("Barnawa Low Cost Primary School")
    new_place = st.text_input("Add New Barnawa Place")
    if new_place:
        st.write("Saved: " + new_place)

# 6 HADITH - WITH VIVID EXPLANATION
elif st.session_state.page == "hadith":
    go_home()
    st.markdown("# 🕌 Hadith")
    st.write("Kutub Al-Sittah - 6 Books - English + Arabic + Vivid Explanation")
    book = st.selectbox("Choose Book", ["Sahih Al-Bukhari", "Sahih Muslim", "Sunan Abu Dawud", "Jami At-Tirmidhi", "Sunan An-Nasai", "Sunan Ibn Majah"])
    st.write("Book: " + book)
    st.write("---")
    st.subheader("1. Search By Hadith Number")
    hadith_number = st.text_input("Hadith Number")
    search_btn = st.button("Search Hadith")
    HADITH_DB = {
        "Sahih Al-Bukhari": {
            "1": "Actions are by intentions, and every person will have only what they intended.",
            "2": "Islam is built on five: Testimony, Prayer, Zakat, Hajj, Fasting.",
            "7": "The best of you is the one who learns Quran and teaches it."
        },
        "Sahih Muslim": {
            "1": "Actions are by intentions.",
            "10": "None of you truly believes until he loves for his brother what he loves for himself.",
            "100": "Purity is half of faith, and Alhamdulillah fills the scale."
        },
        "Sunan Abu Dawud": {
            "1": "Actions are by intentions.",
            "2": "Prayer is the pillar of religion."
        },
        "Jami At-Tirmidhi": {
            "1": "The best of you is the one who learns Quran and teaches it."
        },
        "Sunan An-Nasai": {
            "1": "Actions are by intentions."
        },
        "Sunan Ibn Majah": {
            "1": "Seeking knowledge is obligatory on every Muslim."
        }
    }
    if search_btn:
        if hadith_number:
            found = HADITH_DB.get(book, {}).get(hadith_number.strip())
            if found:
                st.success("Found - " + book + " Hadith No " + hadith_number)
                st.write("Hadith: " + found)
            else:
                st.write("Not yet in app. Tell me, I will add it.")
        else:
            st.write("Type a number first, example: 1")
    st.write("---")
    st.subheader("2. Ask a Question - Answer Like The Prophet")
    q = st.text_input("Your Hadith question")
    ask_btn = st.button("Ask - Get Answer")
    if ask_btn and q:
        qq = q.lower()
        if "parent" in qq or "mother" in qq or "father" in qq:
            answer = "The Prophet was asked: Who deserves my best company? He said: Your mother, then your mother, then your mother, then your father."
            source = "Sahih Al-Bukhari, Sahih Muslim"
            explain = "Mother suffered most, so she deserves most kindness. Father is next. Example: Your mother calls, stop welding, answer softly."
        elif "anger" in qq or "angry" in qq:
            answer = "A man said: Advise me. The Prophet said: Do not become angry. He repeated it: Do not become angry."
            source = "Sahih Al-Bukhari"
            explain = "Anger makes you say what you will regret. Strong person controls himself."
        elif "best" in qq:
            answer = "The Prophet was asked: What is the best deed? He said: Prayer on its time, then kindness to parents, then striving in the way of Allah."
            source = "Sahih Al-Bukhari"
            explain = "Best deed is simple: Pray on time, be good to parents."
        elif "neighbour" in qq or "neighbor" in qq:
            answer = "The Prophet said: Jibril kept advising me about the neighbour until I thought he would make him an heir."
            source = "Sahih Al-Bukhari"
            explain = "Neighbour is almost like family. Do not harm him, share food."
        elif "money" in qq or "rich" in qq:
            answer = "The Prophet said: True richness is not having many things. True richness is richness of the soul."
            source = "Sahih Al-Bukhari"
            explain = "Rich is not big shop. Rich is content heart."
        elif "forgive" in qq or "sorry" in qq:
            answer = "The Prophet said: Be merciful to those on earth, and the One in heaven will be merciful to you."
            source = "Sunan Abu Dawud"
            explain = "If you forgive people, Allah will forgive you."
        elif "prayer" in qq or "salah" in qq:
            answer = "The Prophet said: Prayer is the pillar of religion."
            source = "Sunan Abu Dawud"
            explain = "Salah is pole holding Deen. If Salah is good, all deeds are good."
        elif "knowledge" in qq or "learn" in qq:
            answer = "The Prophet said: Seeking knowledge is obligatory on every Muslim."
            source = "Sunan Ibn Majah"
            explain = "Learning is duty for everyone."
        elif "intention" in qq or "niyyah" in qq:
            answer = "The Prophet said: Actions are by intentions, and every person will have only what they intended."
            source = "Sahih Al-Bukhari No 1"
            explain = "Allah rewards based on WHY you did it."
        elif "love" in qq or "brother" in qq or "sister" in qq:
            answer = "The Prophet said: None of you truly believes until he loves for his brother what he loves for himself."
            source = "Sahih Muslim No 10"
            explain = "Want good for others like you want for yourself."
        else:
            answer = "The Prophet said: The best of you is the one with the best character."
            source = "Sahih Al-Bukhari"
            explain = "Good character is summary of Islam. Be honest, kind, do not cheat."
        st.success("Answer in the way of the Prophet")
        st.write("Hadith: " + answer)
        st.write("Source: " + source)
        st.write("Clear Explanation: " + explain)
    st.write("---")
    st.subheader("3. I Do Not Understand - Explain This Part Vividly")
    st.write("Type the confusing word here. Example: intention, pillar, heir, mercy, soul")
    confusing = st.text_input("Which part confuses you?")
    explain_btn = st.button("Explain This Part Vividly For Me")
    if explain_btn and confusing:
        cc = confusing.lower()
        st.write("You asked about: " + confusing)
        if "intention" in cc or "niyyah" in cc:
            st.write("VIVID - Intention")
            st.write("Intention is like the ENGINE of a car. People see the car body, that is your action. People do not see the engine, that is your intention.")
            st.write("Example: You weld a gate. Body is gate. Engine is WHY. If engine is for Allah, to feed family halal, car goes to Jannah. If engine is to show off, car goes nowhere.")
            st.write("Today: Before work, say in heart: Ya Allah, I do this for You.")
        elif "pillar" in cc or "pole" in cc:
            st.write("VIVID - Pillar")
            st.write("Pillar is like iron pole holding your fence roof. If you remove pole, roof falls.")
            st.write("Salah is pillar of Deen. If you remove Salah, Deen falls.")
            st.write("Today: Do not let work remove your pillar. Stop work, pray, then go back.")
        elif "heir" in cc or "neighbour" in cc or "neighbor" in cc:
            st.write("VIVID - Heir and Neighbour")
            st.write("Heir is the person who gets your property when you die. Like your son gets your shop.")
            st.write("Jibril told the Prophet so many times: Treat neighbour well, until the Prophet thought neighbour will get inheritance like son.")
            st.write("Today: Greet your neighbour, ask: Are you fine?")
        elif "soul" in cc or "rich" in cc:
            st.write("VIVID - Richness of Soul")
            st.write("Imagine two men. Man 1 has 3 shops, 2 cars, but never happy, always wants more, cannot sleep.")
            st.write("Man 2 has small welding shop, one room, but says Alhamdulillah every day, sleeps peacefully.")
            st.write("Who is rich? Man 2. Because his soul is rich.")
            st.write("Today: Count 3 things Allah gave you, say Alhamdulillah.")
        elif "mercy" in cc or "forgive" in cc:
            st.write("VIVID - Mercy")
            st.write("Mercy is like when mother catches you doing wrong, but instead of beating you, she hugs you and says: Do not do it again.")
            st.write("Allah is more merciful than mother. If you show mercy to people, Allah will show mercy to you.")
            st.write("Today: Forgive one person.")
        elif "anger" in cc or "angry" in cc:
            st.write("VIVID - Anger")
            st.write("Anger is like fire in your chest. When fire burns, it burns your tongue first. You say bad words, then fire cools, you regret.")
            st.write("The Prophet said: Do not get angry. Do not let anger control you.")
            st.write("Today: When angry, keep quiet, sit down, drink water, make wudu.")
        elif "brother" in cc or "sister" in cc or "love" in cc:
            st.write("VIVID - Love For Your Brother")
            st.write("Imagine you have one sweet meat. You love it. You want to eat it alone.")
            st.write("Islam says: If you truly believe, you will want your brother to also get sweet meat like you.")
            st.write("Today: Pray for one person to get good like you got.")
        elif "purity" in cc or "clean" in cc or "wudu" in cc:
            st.write("VIVID - Purity")
            st.write("Purity is cleanliness. Body, clothes, shop, heart. When you meet Allah in Salah, you must be clean. That is why wudu.")
            st.write("Today: Before Salah, make fresh wudu, wear clean cloth.")
        else:
            st.write("VIVID explanation for: " + confusing)
            st.write("Tell me in WhatsApp exactly which Hadith and which word confused you, I will explain it with a story from your welding shop.")
            st.write("Try one of these: intention, pillar, heir, soul, mercy, anger, brother, purity")

# 7 ARABIC
elif st.session_state.page == "arabic":
    go_home()
    st.markdown("# 📖 Arabic Course")
    st.write("From Alif To Quran - For Your Sisters Too")
    st.write("Lesson 1: Alif, Ba, Ta")
    st.write("ALIF - BA - TA - THA - JEEM")
    st.write("WALAD - A Boy")
    st.write("QITT - A Cat")
    st.write("BAAB - Door")
    st.write("KITAAB - Book")
    st.write("Lesson 2: How to join letters")
    st.write("Lesson 3: Short Surahs")

# 8 DEEN
elif st.session_state.page == "deen":
    go_home()
    st.markdown("# 🤲 Deen Teacher")
    st.write("1. Salah - 5 Daily Prayers")
    st.write("2. Night Dhikr - Before Sleep")
    st.write("3. Suratul Mulk - Read Every Night")
    st.write("4. Fasting - Monday and Thursday")
    st.write("5. Good Character - Respect Parents")
    dhikr = st.selectbox("Dhikr", ["SubhanAllah 33", "Alhamdulillah 33", "Allahu Akbar 33", "Astaghfirullah", "Ayatul Kursi"])
    st.write("You chose: " + dhikr)

# 9 INTERNET
elif st.session_state.page == "internet":
    go_home()
    st.markdown("# 🌐 Internet Guru")
    st.write("1. Sell your welding on WhatsApp and Facebook")
    st.write("2. Show your designs, people will call you")
    st.write("3. Learn free skills: CapCut, Canva")
    st.write("4. Never pay for fake money doubling")

# 10 PLACES
elif st.session_state.page == "places":
    go_home()
    st.markdown("# 📍 SMI Places")
    st.write("SMI Places - Barnawa And Kaduna")
    place = st.text_input("Name of Place")
    if place:
        st.write("Saved: " + place)
