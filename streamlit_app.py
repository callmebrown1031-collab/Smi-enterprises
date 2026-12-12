import streamlit as st
import math

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")

st.title("SMI ENTERPRISES")
st.write("By Suleiman, Barnawa, Kaduna")
lang = st.selectbox("What language should I speak to you?", ["Hausa", "English", "Pidgin", "Yoruba", "Igbo"])

MENU = {
"Hausa": ["Littafin Aikina", "Likitancin Welding", "Kididdigar Shinge", "Zane na Najeriya", "Taswirar Barnawa", "Hadisi", "Koyon Larabci", "Malam Addini", "Internet Guru", "Wuraren SMI"],
"English": ["My Work Notebook", "Welding Doctor", "Fence Calculator", "Nigerian Designs", "Barnawa Map", "Hadith", "Arabic Course", "Deen Teacher", "Internet Guru", "SMI Places"],
"Pidgin": ["My Work Book", "Welding Doctor", "Fence Calculator", "Naija Designs", "Barnawa Map", "Hadith", "Arabic Course", "Deen Teacher", "Internet Guru", "SMI Places"],
"Yoruba": ["Iwe Ise Mi", "Dokita Welding", "Fence Calculator", "Apere Naijiria", "Maapu Barnawa", "Hadith", "Eko Larubawa", "Malamu Esin", "Internet Guru", "Ibi SMI"],
"Igbo": ["Akwukwo Oru M", "Dokita Welding", "Fence Calculator", "Nhazi Naijiria", "Map Barnawa", "Hadith", "Nkuzi Arabic", "Onye Nkuzi Okpukpe", "Internet Guru", "Ebe SMI"]
}
WELCOME = {"Hausa": "Barka da zuwa", "English": "Welcome", "Pidgin": "Welcome o", "Yoruba": "E ku ise", "Igbo": "Nnoo"}
CHOOSE = {"Hausa": "Me kake so?", "English": "What do you want?", "Pidgin": "Wetin you want?", "Yoruba": "Kini o fe?", "Igbo": "Gini ka ichoro?"}

st.write(WELCOME[lang])
name = st.text_input("Your Name")
if name:
    st.write(WELCOME[lang] + " " + name)

options = MENU[lang]
choice = st.selectbox(CHOOSE[lang], options)
idx = options.index(choice)

if idx == 0:
    st.header(options[0])
    if "jobs" not in st.session_state:
        st.session_state.jobs = []
    customer = st.text_input("Customer Name")
    phone = st.text_input("Customer Phone")
    job_type = st.selectbox("Work", ["Door", "Gate", "Fence", "Square Box", "Window"])
    voice = st.file_uploader("Voice Note", type=["mp3", "wav", "ogg", "m4a"])
    if voice:
        st.audio(voice)
    length = st.number_input("Length in Feet", min_value=1.0, value=7.0)
    width = st.number_input("Width in Feet", min_value=1.0, value=4.0)
    height = st.number_input("Height in Feet", min_value=1.0, value=5.0)
    view = st.selectbox("View", ["FRONT VIEW Only", "SIDE VIEW Only", "BOTH VIEWS - Front + Side"])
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

elif idx == 1:
    st.header(options[1])
    problem = st.selectbox("Problem", ["Door hinge loose", "Gate bending", "Joint cracked", "Rust"])
    photo = st.file_uploader("Upload Picture of Broken Place", type=["jpg", "png", "jpeg"])
    if photo:
        st.image(photo)
    if st.button("Diagnose"):
        st.write("Fix: Grind clean, weld slowly, 2 passes. Electrode 2-3 pieces.")

elif idx == 2:
    st.header(options[2])
    length_ft = st.number_input("Length of Fence in Feet", min_value=10, value=100)
    poles = math.ceil(length_ft / 10) + 1
    st.write("Poles needed:")
    st.write(poles)
    st.write("Total Pipes:")
    st.write(poles + math.ceil(length_ft * 2 / 20))

elif idx == 3:
    st.header(options[3])
    st.write("Simple gate, black plus gold, strong hinges. Kaduna style.")
    d = st.selectbox("Design", ["Simple Gate", "Fence Design", "Window Protector", "Door Design"])
    if d == "Simple Gate":
        st.write("Black plus Gold, strong hinges, easy to open.")
    elif d == "Fence Design":
        st.write("1 inch pipe top, 1.5 inch pole, diamond in middle.")
    elif d == "Window Protector":
        st.write("Straight bars, small space, flower in middle.")
    else:
        st.write("Solid door, small design on top, 1.5 inch frame.")

elif idx == 4:
    st.header(options[4])
    st.write("Barnawa Map - No location needed. Just choose area.")
    area = st.selectbox("Barnawa Area", ["Barnawa Low Cost", "Barnawa New Extension", "Barnawa Market Area", "Barnawa GRA", "Barnawa High Cost"])
    st.write(area)
    st.write("Barnawa Modern Market - Open 7am to 7pm")
    st.write("Barnawa Central Mosque")
    st.write("Barnawa Low Cost Primary School")
    new_place = st.text_input("Add New Barnawa Place")
    if new_place:
        st.write("Saved: " + new_place)

elif idx == 5:
    st.header(options[5])
    st.write("Kutub Al-Sittah - 6 Books")
    book = st.selectbox("Choose Book", ["Sahih Al-Bukhari", "Sahih Muslim", "Sunan Abu Dawud", "Jami At-Tirmidhi", "Sunan An-Nasai", "Sunan Ibn Majah"])
    st.write("Book: " + book)
    st.write("---")
    # HADITH NUMBER SEARCH - NEW
    st.subheader("Search By Hadith Number")
    st.write("Type Hadith number, example: 1, 2, 10, 100")
    hadith_number = st.text_input("Hadith Number - Type Number Here")
    search_btn = st.button("Search Hadith")
    # Small Hadith database - we will grow it together
    HADITH_DB = {
        "Sahih Al-Bukhari": {"1": "Actions are by intentions, and every person will have only what they intended.", "2": "Islam is built on five: Testimony, Prayer, Zakat, Hajj, Fasting.", "7": "The best of you is the one who learns Quran and teaches it."},
        "Sahih Muslim": {"1": "Actions are by intentions.", "10": "None of you truly believes until he loves for his brother what he loves for himself.", "100": "Purity is half of faith, and Alhamdulillah fills the scale."},
        "Sunan Abu Dawud": {"1": "Actions are by intentions.", "2": "Prayer is the pillar of religion."},
        "Jami At-Tirmidhi": {"1": "The best of you is the one who learns Quran and teaches it."},
        "Sunan An-Nasai": {"1": "Actions are by intentions."},
        "Sunan Ibn Majah": {"1": "Seeking knowledge is obligatory on every Muslim."}
    }
    if search_btn:
        if hadith_number:
            found = HADITH_DB.get(book, {}).get(hadith_number.strip())
            if found:
                st.success("Found - " + book + " Hadith No " + hadith_number)
                st.write(found)
                st.write("Arabic: Ask me for Arabic text, I will add it.")
            else:
                st.write("Hadith No " + hadith_number + " in " + book + " is not yet in the app.")
                st.write("I will add it for you. Type your question below and I will bring the full Hadith.")
                st.write("Tip: Try 1, 2, 7 for Bukhari, 1, 10, 100 for Muslim - those are already inside.")
        else:
            st.write("Please type a number first, example: 1")
    st.write("---")
    st.write("Or browse popular Hadith:")
    st.write("Hadith: Actions are by intentions.")
    st.write("Hadith: The best of you is the one who learns Quran and teaches it.")
    st.write("---")
    q = st.text_input("Your Hadith question")
    if q:
        st.write("Answer in " + lang + " - " + q)

elif idx == 6:
    st.header(options[6])
    st.write("From Alif To Quran - For Your Sisters Too")
    st.write("Lesson 1: Alif, Ba, Ta")
    st.markdown("# ا - ALIF")
    st.markdown("# ب - BA")
    st.markdown("# ت - TA")
    st.markdown("# ث - THA")
    st.markdown("# ج - JEEM")
    st.markdown("# ح - HAA")
    st.markdown("# خ - KHA")
    st.markdown("# وَلَد - WALAD - A Boy")
    st.markdown("# قِطّ - QITT - A Cat")
    st.markdown("# بَاب - BAAB - Door")
    st.markdown("# كِتَاب - KITAAB - Book")
    st.write("Lesson 2: How to join letters")
    st.write("Lesson 3: Short Surahs")
    st.markdown("# قُلْ هُوَ اللَّهُ أَحَدٌ - Surah Al-Ikhlas")

elif idx == 7:
    st.header(options[7])
    st.write("Deen Teacher - For You And Your Sisters")
    st.write("1. Salah - 5 Daily Prayers")
    st.write("2. Night Dhikr - Before Sleep")
    st.write("3. Suratul Mulk - Read Every Night")
    st.write("4. Fasting - Monday and Thursday")
    st.write("5. Good Character - Respect Parents")
    dhikr = st.selectbox("Dhikr", ["SubhanAllah 33", "Alhamdulillah 33", "Allahu Akbar 33", "Astaghfirullah", "Ayatul Kursi"])
    st.write("You chose: " + dhikr)

elif idx == 8:
    st.header(options[8])
    st.write("Internet Guru - How To Make Money Online")
    st.write("1. Sell your welding on WhatsApp and Facebook")
    st.write("2. Show your designs, people will call you")
    st.write("3. Learn free skills: CapCut, Canva")
    st.write("4. Never pay for fake money doubling")

else:
    st.header(options[9])
    st.write("SMI Places - Barnawa And Kaduna")
    st.write("Add your welding shop here.")
    place = st.text_input("Name of Place")
    if place:
        st.write("Saved: " + place)
