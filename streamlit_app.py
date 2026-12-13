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
    st.write("Kutub Al-Sittah - 6 Books - English + Arabic")
    book = st.selectbox("Choose Book", ["Sahih Al-Bukhari", "Sahih Muslim", "Sunan Abu Dawud", "Jami At-Tirmidhi", "Sunan An-Nasai", "Sunan Ibn Majah"])
    st.write("Book: " + book)
    st.write("---")
    st.subheader("Search By Hadith Number")
    hadith_number = st.text_input("Hadith Number - Type Number Here")
    search_btn = st.button("Search Hadith")
    HADITH_DB = {
        "Sahih Al-Bukhari": {
            "1": ("Actions are by intentions, and every person will have only what they intended.", "إِنَّمَا الْأَعْمَالُ بِالنِّيَّاتِ", "Allah looks at your heart, not just your action. If your intention is for Allah, you get reward. If it is for show, you get nothing. Example: If you weld a gate to help people and please Allah, it is ibadah. If you do it only to show off, you lose reward."),
            "2": ("Islam is built on five: Testimony, Prayer, Zakat, Hajj, Fasting.", "بُنِيَ الْإِسْلَامُ عَلَى خَمْسٍ", "Islam stands on 5 pillars like a house stands on pillars. If you remove one, the house falls. First is Shahada, then Salah, Zakat, Hajj, Fasting. Start with Salah, never leave it."),
            "7": ("The best of you is the one who learns Quran and teaches it.", "خَيْرُكُمْ مَنْ تَعَلَّمَ الْقُرْآنَ وَعَلَّمَهُ", "The best person is not the richest, it is the one who learns Quran and teaches others. If you learn one Surah and teach your sister, you are among the best.")
        },
        "Sahih Muslim": {
            "1": ("Actions are by intentions.", "إِنَّمَا الْأَعْمَالُ بِالنِّيَّاتِ", "Before you do anything, fix your heart. Ask: Am I doing this for Allah?"),
            "10": ("None of you truly believes until he loves for his brother what he loves for himself.", "لَا يُؤْمِنُ أَحَدُكُمْ حَتَّى يُحِبَّ لِأَخِيهِ مَا يُحِبُّ لِنَفْسِهِ", "True faith means you want good for others like you want for yourself. If you want a good job, pray your brother gets a good job too. Do not be jealous. Jealousy spoils your heart."),
            "100": ("Purity is half of faith, and Alhamdulillah fills the scale.", "الطُّهُورُ شَطْرُ الْإِيمَانِ", "Cleanliness is half of Islam. Keep your body, clothes, shop, and heart clean. Say Alhamdulillah always, it is heavy on the scale on Judgement Day.")
        },
        "Sunan Abu Dawud": {
            "1": ("Actions are by intentions.", "إِنَّمَا الْأَعْمَالُ بِالنِّيَّاتِ", "Your intention decides your reward."),
            "2": ("Prayer is the pillar of religion.", "الصَّلَاةُ عِمَادُ الدِّينِ", "Salah is like the pillar holding a roof. Without pillar, roof falls. Without Salah, Deen falls. Never leave Salah for work.")
        },
        "Jami At-Tirmidhi": {
            "1": ("The best of you is the one who learns Quran and teaches it.", "خَيْرُكُمْ مَنْ تَعَلَّمَ الْقُرْآنَ وَعَلَّمَهُ", "Learn and teach. Even one letter is great.")
        },
        "Sunan An-Nasai": {
            "1": ("Actions are by intentions.", "إِنَّمَا الْأَعْمَالُ بِالنِّيَّاتِ", "Fix your intention first.")
        },
        "Sunan Ibn Majah": {
            "1": ("Seeking knowledge is obligatory on every Muslim.", "طَلَبُ الْعِلْمِ فَرِيضَةٌ عَلَى كُلِّ مُسْلِمٍ", "Learning Deen is not optional, it is duty. Every Muslim, man and woman, must learn how to pray, fast, and live as Muslim.")
        }
    }
    if search_btn:
        if hadith_number:
            found = HADITH_DB.get(book, {}).get(hadith_number.strip())
            if found:
                st.success("Found - " + book + " Hadith No " + hadith_number)
                st.write("1. HADITH - English:")
                st.write(found[0])
                st.write("Arabic:")
                st.markdown("# " + found[1])
                st.write("2. CLEAR EXPLANATION - What it means for you:")
                st.write(found[2])
                st.write("3. WHAT TO DO TODAY:")
                st.write("Read it 2 times, tell one person today, and do one small action from it.")
            else:
                st.write("Hadith No " + hadith_number + " in " + book + " is not yet in the app.")
        else:
            st.write("Please type a number first, example: 1")
    st.write("---")
    st.subheader("Ask a Question - Answer Like The Prophet ﷺ + Clear Explanation")
    st.write("Ask as people asked him. The app will explain it clearly, like a teacher for you and your sisters.")
    q = st.text_input("Your Hadith question - Type here")
    explain = st.checkbox("Explain it clearly for me", value=True)
    ask_btn = st.button("Ask - Get Prophet's Answer")
    if ask_btn and q:
        qq = q.lower()
        if "parent" in qq or "mother" in qq or "father" in qq or "mama" in qq or "baba" in qq:
            answer = "The Prophet ﷺ was asked: Who deserves my best company? He said: Your mother, then your mother, then your mother, then your father."
            arabic = "أُمُّكَ ثُمَّ أُمُّكَ ثُمَّ أُمُّكَ ثُمَّ أَبُوكَ"
            source = "Sahih Al-Bukhari, Sahih Muslim"
            expl = "Why mother 3 times? Because mother carried you 9 months, gave birth with pain, breastfed you, and stayed awake at night for you. Father is mentioned once because his struggle is also great, but mother suffered more. This does not mean you forget father. It means you must respect mother extra, and respect father too. Example: If you have 1000 Naira, give your mother first, speak to her softly, never shout. Call her, help her carry load, pray for her."
            action = "Today: Call your mother, say Salam, ask: Mama, do you need anything? Do one work for her without her asking."
        elif "anger" in qq or "angry" in qq or "vex" in qq:
            answer = "A man said: Advise me. The Prophet ﷺ said: Do not become angry. He repeated it: Do not become angry."
            arabic = "لَا تَغْضَبْ"
            source = "Sahih Al-Bukhari"
            expl = "Anger makes you say and do what you will regret. The Prophet ﷺ said do not get angry, because anger is from Shaytan. When you are angry, your heart is hot, your tongue is fast. That is why he said control it. Real strength is not fighting, it is controlling yourself. Example: If a customer insults your welding price, do not shout. Keep quiet, breathe, say Audhubillah."
            action = "Today: When you feel anger, keep quiet for 10 seconds, sit down, make wudu, do not reply until you are calm."
        elif "best" in qq and ("deed" in qq or "action" in qq or "work" in qq):
            answer = "The Prophet ﷺ was asked: What is the best deed? He said: Prayer on its time, then kindness to parents, then striving in the way of Allah."
            arabic = "الصَّلَاةُ عَلَى وَقْتِهَا، ثُمَّ بِرُّ الْوَالِدَيْنِ"
            source = "Sahih Al-Bukhari, Sahih Muslim"
            expl = "Best deed is not big money or big name. First is Salah on time. That means when Adhan calls, you stop welding and pray. Second is kindness to parents. Third is striving for Allah. So if you want to be best, start with these 3, not with showing off."
            action = "Today: Pray all 5 Salah on time, and do one kind thing for your parents."
        elif "neighbour" in qq or "neighbor" in qq:
            answer = "The Prophet ﷺ said: Jibril kept advising me about the neighbour until I thought he would make him an heir."
            arabic = "مَا زَالَ جِبْرِيلُ يُوصِينِي بِالْجَارِ"
            source = "Sahih Al-Bukhari"
            expl = "Your neighbour is almost like family in Islam. You must not harm him, do not make noise at night, do not block his road, share food with him. In Barnawa, your neighbour is the first person to help
