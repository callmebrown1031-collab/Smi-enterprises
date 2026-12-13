import streamlit as st
import math

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌", layout="wide")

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

# TRANSLATION DICTIONARY - EVERYTHING
T = {
"Hausa": {
"by": "Na SMI Enterprises, Barnawa, Kaduna",
"tools": "Kayan Aiki",
"tap": "Danna kowanne katin don bude shi",
"back": "Koma Gida",
"work": "Littafin Aikina",
"work_desc": "Ajiye aikin abokin ciniki",
"doctor": "Likitancin Welding",
"doctor_desc": "Gyara aikin da ya karye",
"fence": "Kididdigar Shinge",
"fence_desc": "Kida sanduna da paip",
"design": "Zane na Najeriya",
"design_desc": "Zanen kofa da shinge",
"map": "Taswirar Barnawa",
"map_desc": "Wuraren da ke Barnawa",
"hadith": "Hadisi",
"hadith_desc": "Koyi Hadisi a bayyane",
"arabic": "Koyon Larabci",
"arabic_desc": "Daga Alif zuwa Alkurani",
"deen": "Malam Addini",
"deen_desc": "Sallah da Zikiri",
"internet": "Internet Guru",
"internet_desc": "Sami kudi a internet",
"places": "Wuraren SMI",
"places_desc": "Wuraren shagonka",
"cust_name": "Sunan Abokin Ciniki",
"cust_phone": "Lambar Waya ta Abokin Ciniki",
"work_type": "Aiki",
"voice": "Sakon Murya",
"length": "Tsawon a Kafa",
"width": "Fadi a Kafa",
"height": "Tsayi a Kafa",
"view": "Hango",
"note": "Bayani",
"save": "Ajiye Wannan Aikin",
"saved": "An Ajiye",
"problem": "Matsala",
"upload_pic": "Dora Hoton Wurin da ya Karye",
"diagnose": "Bincika",
"fix": "Gyara: Goge da kyau, yi welding a hankali, sau 2.",
"fence_len": "Tsawon Shinge a Kafa",
"poles": "Sandunan da ake bukata:",
"pipes": "Jimillar Paip:",
"design_q": "Zane",
"area": "Yankin Barnawa",
"add_place": "Kara Sabon Wuri a Barnawa",
"hadith_sub": "Kutub Al-Sittah - Littattafai 6 - Turanci da Larabci da Bayani Mai Bayyane",
"choose_book": "Zabi Littafi",
"search_num": "1. Nema da Lambar Hadisi",
"hadith_num": "Lambar Hadisi",
"search_btn": "Nemi Hadisi",
"found": "An Samu",
"not_found": "Ba a cikin app tukuna. Ka fada min, zan kara shi.",
"type_num": "Rubuta lamba da farko, misali: 1",
"ask_q": "2. Yi Tambaya - Amsa Kamar Annabi",
"your_q": "Tambayarka ta Hadisi",
"ask_btn": "Tambaya - Samu Amsa",
"answer_title": "Amsa a hanyar Annabi",
"hadith_label": "Hadisi: ",
"source_label": "Madogara: ",
"explain_label": "Bayani Mai Bayyane: ",
"confuse_title": "3. Ba Ka Gane Ba - Bayyana Wannan Bangare A Bayyane",
"confuse_hint": "Rubuta kalmar da ke dame ka anan. Misali: niyyah, ginshiki, magaji, rahama, rai",
"confuse_q": "Wanne bangare ne ke dame ka?",
"explain_btn": "Bayyana Wannan Bangare A Bayyane Gareni",
"asked": "Ka tambaya game da: ",
"try_words": "Gwada daya daga cikin wadannan: niyyah, ginshiki, magaji, rai, rahama, fushi, dan uwa, tsarki",
"arabic_title": "Daga Alif Zuwa Alkurani - Ga Yayyanka ma",
"arabic_l1": "Darasi 1: Alif, Ba, Ta",
"arabic_l2": "Darasi 2: Yadda ake hada haruffa",
"arabic_l3": "Darasi 3: Gajerun Surori",
"deen_1": "1. Sallah - Sallah 5 a Rana",
"deen_2": "2. Zikirin Dare - Kafin Barci",
"deen_3": "3. Suratul Mulk - Karanta Kowane Dare",
"deen_4": "4. Azumi - Litinin da Alhamis",
"deen_5": "5. Hal
