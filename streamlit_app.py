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

T = {}
T["Hausa"] = ["Na SMI Enterprises, Barnawa, Kaduna","Kayan Aiki","Danna kowanne katin don bude shi","Koma Gida","Littafin Aikina","Ajiye aikin abokin ciniki","Likitancin Welding","Gyara aikin da ya karye","Kididdigar Shinge","Kida sanduna da paip","Zane na Najeriya","Zanen kofa da shinge","Taswirar Barnawa","Wuraren da ke Barnawa","Hadisi","Koyi Hadisi a bayyane","Koyon Larabci","Daga Alif zuwa Alkurani","Malam Addini","Sallah da Zikiri","Internet Guru","Sami kudi a internet","Wuraren SMI","Wuraren shagonka"]
T["English"] = ["By SMI Enterprises, Barnawa, Kaduna","Tools","Tap any card to open it","Back to Home","My Work Notebook","Save customer jobs","Welding Doctor","Fix broken work","Fence Calculator","Count pipes and poles","Nigerian Designs","Gate and fence designs","Barnawa Map","Places in Barnawa","Hadith","Learn Hadith vividly","Arabic Course","From Alif to Quran","Deen Teacher","Salah and Dhikr","Internet Guru","Make money online","SMI Places","Your shop places"]
T["Pidgin"] = ["Na SMI Enterprises, Barnawa, Kaduna","Tools","Press any card to open am","Go Back Home","My Work Book","Save customer work","Welding Doctor","Fix work wey spoil","Fence Calculator","Count pipe and pole","Naija Designs","Gate and fence design","Barnawa Map","Places for Barnawa","Hadith","Learn Hadith well well","Arabic Course","From Alif to Quran","Deen Teacher","Salah and Dhikr","Internet Guru","Make money for internet","SMI Places","Your shop places"]
T["Yoruba"] = ["Lati odo SMI Enterprises, Barnawa, Kaduna","Awon Ohun Elo","Te eyikeyi kaadi lati si i","Pada si Ile","Iwe Ise Mi","Fi ise onibara pamo","Dokita Welding","Tun ise ti o baje se","Fence Calculator","Ka awon opo ati paipu","Apere Naijiria","Apere enu ona ati odi","Maapu Barnawa","Awon ibi ni Barnawa","Hadith","Ko Hadith ni kedere","Eko Larubawa","Lati Alif si Kurani","Malamu Esin","Adura ati Zikiri","Internet Guru","Ri owo lori internet","Ibi SMI","Awon ibi ile ise re"]
T["Igbo"] = ["Site na SMI Enterprises, Barnawa, Kaduna","Ngwaoru","Pia kaadi obula ka imepe ya","Laghachi n Ulo","Akwukwo Oru M","Chekwaa oru onye ahia","Dokita Welding","Dozie oru mebiri emebi","Fence Calculator","Guo osisi na paipu","Nhazi Naijiria","Nhazi onu uzo na ngere","Map Barnawa","Ebe ndi di na Barnawa","Hadith","Muta Hadith nke oma","Nkuzi Arabic","Site na Alif ruo Quran","Onye Nkuzi Okpukpe","
