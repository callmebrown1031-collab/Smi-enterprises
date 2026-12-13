import streamlit as st
import math
st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌", layout="wide")
st.markdown("<style>.stApp{background:#0F0F0F;color:white}h1,h2,h3,p,label{color:white!important}div[data-testid='stButton']>button{background:#1E1E1E;color:white;border:none;border-radius:20px;height:150px;width:100%;font-size:16px;text-align:left;padding:15px;white-space:pre-wrap}</style>", unsafe_allow_html=True)
if "page" not in st.session_state:
    st.session_state.page = "home"
if "jobs" not in st.session_state:
    st.session_state.jobs = []
lang = st.selectbox("Language", ["Hausa", "English", "Pidgin", "Yoruba", "Igbo"])
# English default
a = ["By SMI Enterprises, Barnawa, Kaduna","Tools","Tap any card to open it","Back to Home","My Work Notebook","Save customer jobs","Welding Doctor","Fix broken work","Fence Calculator","Count pipes and poles","Nigerian Designs","Gate and fence designs","Barnawa Map","Places in Barnawa","Hadith","Learn Hadith vividly","Arabic Course","From Alif to Quran","Deen Teacher","Salah and Dhikr","Internet Guru","Make money online","SMI Places","Your shop places"]
if lang == "Hausa":
    a = ["Na SMI Enterprises, Barnawa, Kaduna","Kayan Aiki","Danna kowanne katin don bude shi","Koma Gida","Littafin Aikina","Ajiye aikin abokin ciniki","Likitancin Welding","Gyara aikin da ya karye","Kididdigar Shinge","Kida sanduna da paip","Zane na Najeriya","Zanen kofa da shinge","Taswirar Barnawa","Wuraren da ke Barnawa","Hadisi","Koyi Hadisi a bayyane","Koyon Larabci","Daga Alif zuwa Alkurani","Malam Addini","Sallah da Zikiri","Internet Guru","Sami kudi a internet","Wuraren SMI","Wuraren shagonka"]
if lang == "Pidgin":
    a = ["Na SMI Enterprises, Barnawa, Kaduna","Tools","Press any card to open am","Go Back Home","My Work Book","Save customer work","Welding Doctor","Fix work wey spoil","Fence Calculator","Count pipe and pole","Naija Designs","Gate and fence design","Barnawa Map","Places for Barnawa","Hadith","Learn Hadith well well","Arabic Course","From Alif to Quran","Deen Teacher","Salah and Dhikr","Internet Guru","Make money for internet","SMI Places","Your shop places"]
if lang == "Yoruba":
    a = ["Lati odo SMI Enterprises, Barnawa, Kaduna","Awon Ohun Elo","Te eyikeyi kaadi lati si i","Pada si Ile","Iwe Ise Mi","Fi ise onibara pamo","Dokita Welding","Tun ise ti o baje se","Fence Calculator","Ka awon opo ati paipu","Apere Naijiria","Apere enu ona ati odi","Maapu Barnawa","Awon ibi ni Barnawa","Hadith","Ko Hadith ni kedere","Eko Larubawa","Lati Alif si Kurani","Malamu Esin","Adura ati Zikiri","Internet Guru","Ri owo lori internet","Ibi SMI","Awon ibi ile ise re"]
if lang == "Igbo":
    a = ["Site na SMI Enterprises, Barnawa, Kaduna","Ngwaoru","Pia kaadi obula ka imepe ya","Laghachi n Ulo","Akwukwo Oru M","Chekwaa oru onye ahia","Dokita Welding","Dozie oru mebiri emebi","Fence Calculator","Guo osisi na paipu","Nhazi Naijiria","Nhazi onu uzo na ngere","Map Barnawa","Ebe ndi di na Barnawa","Hadith","Muta Hadith nke oma","Nkuzi Arabic","Site na Alif ruo Quran","Onye Nkuzi Okpukpe","Ekpere na Zikiri","Internet Guru","Nweta ego na internet","Ebe SMI","Ebe ulo ahia gi"]
BY, TOOLS, TAP, BACK = a[0], a[1], a[2], a[3]
CARDS = [(a[4], a[5], "work"), (a[6], a[7], "doctor"), (a[8], a[9], "fence"), (a[10], a[11], "design"), (a[12], a[13], "map"), (a[14], a[15], "hadith"), (a[16], a[17], "arabic"), (a[18], a[19], "deen"), (a[20], a[21], "internet"), (a[22], a[23], "places")]
def home():
    if st.button("Back - " + BACK):
        st.session_state.page = "home"
        st.rerun()
if st.session_state.page == "home":
    st.markdown("# SMI ENTERPRISES")
    st.write(BY)
    st.markdown("### " + TOOLS)
    st.write(TAP)
    for i in range(0, 10, 2):
        c1, c2 = st.columns(2)
        with c1:
            if st.button(CARDS[i][0] + "\n" + CARDS[i][1]):
                st.session_state.page = CARDS[i][2]
                st.rerun()
        with c2:
            if st.button(CARDS[i+1][0] + "\n" + CARDS[i+1][1]):
                st.session_state.page = CARDS[i+1][2]
                st.rerun()
elif st.session_state.page == "work":
    home()
    st.markdown("# " + a[4])
    cu = st.text_input("Customer Name")
    ph = st.text_input("Customer Phone")
    jt = st.selectbox("Work", ["Door", "Gate", "Fence", "Square Box", "Window"])
    v = st.file_uploader("Voice Note", type=["mp3", "wav", "ogg", "m4a"])
    if v:
        st.audio(v)
    ln = st.number_input("Length Feet", value=7.0)
    wd = st.number_input("Width Feet", value=4.0)
    ht = st.number_input("Height Feet", value=5.0)
    vw = st.selectbox("View", ["FRONT Only", "SIDE Only", "BOTH"])
    p = st.file_uploader("Upload Photo", type=["jpg", "png", "jpeg"])
    if p:
        st.image(p)
    nt = st.text_area("Note")
    if st.button("Save This Job"):
        if cu:
            st.session_state.jobs.append(cu)
            st.success("Saved")
    for j in st.session_state.jobs:
        st.write(j)
elif st.session_state.page == "doctor":
    home()
    st.markdown("# " + a[6])
    pr = st.selectbox("Problem", ["Hinge loose", "Gate bending", "Joint cracked", "Rust"])
    p = st.file_uploader("Upload Picture", type=["jpg", "png", "jpeg"])
    if p:
        st.image(p)
    if st.button("Diagnose"):
        st.write("Fix: Grind clean, weld slowly, 2 passes.")
elif st.session_state.page == "fence":
    home()
    st.markdown("# " + a[8])
    lf = st.number_input("Length Feet", value=100)
    poles = math.ceil(lf / 10) + 1
    st.write("Poles:")
    st.write(poles)
    st.write("Pipes:")
    st.write(poles + math.ceil(lf * 2 / 20))
elif st.session_state.page == "design":
    home()
    st.markdown("# " + a[10])
    d = st.selectbox("Design", ["Simple Gate", "Fence Design", "Window Protector", "Door Design"])
    st.write("Black plus Gold, strong hinges. Good design for Barnawa.")
elif st.session_state.page == "map":
    home()
    st.markdown("# " + a[12])
    ar = st.selectbox("Area", ["Barnawa Low Cost", "Barnawa New Extension", "Barnawa Market", "Barnawa GRA", "Barnawa High Cost"])
    st.write(ar)
    st.write("Barnawa Modern Market - 7am to 7pm")
    st.write("Barnawa Central Mosque")
    st.write("Barnawa Low Cost Primary School")
elif st.session_state.page == "hadith":
    home()
    st.markdown("# " + a[14])
    st.write("Kutub Al-Sittah - 6 Books")
    bk = st.selectbox("Book", ["Sahih Al-Bukhari", "Sahih Muslim", "Sunan Abu Dawud", "Jami At-Tirmidhi", "Sunan An-Nasai", "Sunan Ibn Majah"])
    st.write("Book: " + bk)
    num = st.text_input("Hadith Number")
    if st.button("Search Hadith"):
        if num == "1":
            st.write("Hadith: Actions are by intentions.")
        elif num == "7":
            st.write("Hadith: Best of you learns Quran and teaches it.")
        elif num == "10":
            st.write("Hadith: Love for your brother what you love for yourself.")
        else:
            st.write("Not yet in app. Tell me, I will add it.")
    q = st.text_input("Your Hadith question")
    if st.button("Ask - Get Answer"):
        qq = q.lower()
        if "mother" in qq or "father" in qq or "parent" in qq:
            st.write("Hadith: Your mother, then your mother, then your mother, then your father.")
            st.write("Explain: Mother suffered most.")
        elif "anger" in qq:
            st.write("Hadith: Do not become angry.")
            st.write("Explain: Anger makes you regret.")
        elif "neighbour" in qq or "neighbor" in qq:
            st.write("Hadith: Jibril advised me about neighbour until I thought he would be heir.")
            st.write("Explain: Neighbour is like family.")
        elif "intention" in qq or "niyyah" in qq:
            st.write("Hadith: Actions are by intentions.")
            st.write("Explain: Intention is like engine of car. Body is action, engine is why.")
        else:
            st.write("Hadith: Best of you is one with best character.")
            st.write("Explain: Be honest, kind, do not cheat.")
    cf = st.text_input("Which word confuses you? Try: intention, pillar, heir, soul, mercy, anger")
    if st.button("Explain Vividly"):
        cc = cf.lower()
        if "intention" in cc:
            st.write("Intention is ENGINE of car. Body is action. Engine is why.")
        elif "pillar" in cc:
            st.write("Pillar is iron pole holding roof. Salah is pillar of Deen.")
        elif "heir" in cc:
            st.write("Heir gets your shop when you die. Like your son gets shop.")
        elif "soul" in cc:
            st.write("Rich soul: Small shop but Alhamdulillah every day is rich.")
        elif "mercy" in cc:
            st.write("Mercy: Mother hugs you, not beats you. Forgive people.")
        elif "anger" in cc:
            st.write("Anger is fire in chest. Keep quiet, sit down, drink water.")
        else:
            st.write("Try: intention, pillar, heir, soul, mercy, anger")
elif st.session_state.page == "arabic":
    home()
    st.markdown("# " + a[16])
    st.write("Lesson 1: Alif, Ba, Ta")
    st.write("ALIF - BA - TA - THA - JEEM")
    st.write("WALAD - Boy")
    st.write("BAAB - Door")
    st.write("KITAAB - Book")
    st.write("Lesson 2: How to join letters")
    st.write("Lesson 3: Short Surahs")
elif st.session_state.page == "deen":
    home()
    st.markdown("# " + a[18])
    st.write("1. Salah - 5 Daily Prayers")
    st.write("2. Night Dhikr - Before Sleep")
    st.write("3. Suratul Mulk - Every Night")
    st.write("4. Fasting - Monday and Thursday")
    st.write("5. Good Character - Respect Parents")
    dh = st.selectbox("Dhikr", ["SubhanAllah 33", "Alhamdulillah 33", "Allahu Akbar 33", "Astaghfirullah", "Ayatul Kursi"])
    st.write("You chose: " + dh)
elif st.session_state.page == "internet":
    home()
    st.markdown("# " + a[20])
    st.write("1. Sell welding on WhatsApp and Facebook")
    st.write("2. Show designs, people will call you")
    st.write("3. Learn free skills: CapCut, Canva")
    st.write("4. Never pay for fake money doubling")
elif st.session_state.page == "places":
    home()
    st.markdown("# " + a[22])
    st.write("SMI Places - Barnawa And Kaduna")
    pl = st.text_input("Name of Place")
    if pl:
        st.write("Saved: " + pl)
