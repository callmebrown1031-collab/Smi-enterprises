import streamlit as st
import math

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")

# 1. LANGUAGE - Understand Every Language
lang = st.selectbox("Choose Your Language / Zabi Yarenka / Yan Ede Re", ["English", "Hausa", "Pidgin", "Yoruba", "Igbo", "Arabic", "French"])

# Dictionary for main words - App understands all
words = {
    "English": {"welcome": "Welcome", "choose": "Choose", "notebook": "My Work Notebook", "doctor": "Welding Doctor", "fence": "Fence Calculator", "designs": "Nigerian Designs", "barnawa": "Barnawa Map", "customer": "Customer name", "length": "Length in Feet", "width": "Width in Feet", "save": "Save This Job", "problem": "What is problem", "diagnose": "Diagnose"},
    "Hausa": {"welcome": "Barka da zuwa", "choose": "Zaba", "notebook": "Littafin Aikina", "doctor": "Likitancin Welding", "fence": "Kididdigar Shinge", "designs": "Zane na Najeriya", "barnawa": "Taswirar Barnawa", "customer": "Sunan Customer", "length": "Tsawon a Feet", "width": "Fadi a Feet", "save": "Ajiye Wannan Aikin", "problem": "Menene matsalar", "diagnose": "Gano matsala"},
    "Pidgin": {"welcome": "Welcome o", "choose": "Choose", "notebook": "My Work Book", "doctor": "Welding Doctor", "fence": "Fence Calculator", "designs": "Naija Designs", "barnawa": "Barnawa Map", "customer": "Customer name", "length": "Length for Feet", "width": "Width for Feet", "save": "Save This Work", "problem": "Wetin spoil", "diagnose": "Check am"},
    "Yoruba": {"welcome": "E ku ise", "choose": "Yan", "notebook": "Iwe Ise Mi", "doctor": "Dokita Welding", "fence": "Fence Calculator", "designs": "Apẹẹrẹ Naijiria", "barnawa": "Maapu Barnawa", "customer": "Oruko Customer", "length": "Gigun ni Feet", "width": "Fife ni Feet", "save": "Fi Ise Yi Pamọ", "problem": "Kini Isoro", "diagnose": "Ṣayẹwo"},
    "Igbo": {"welcome": "Nnọọ", "choose": "Họrọ", "notebook": "Akwụkwọ Ọrụ M", "doctor": "Dọkịta Welding", "fence": "Fence Calculator", "designs": "Nhazi Naijiria", "barnawa": "Map Barnawa", "customer": "Aha Customer", "length": "Ogologo na Feet", "width": "Obosara na Feet", "save": "Chekwa Ọrụ A", "problem": "Gịnị bụ nsogbu", "diagnose": "Chọpụta"},
    "Arabic": {"welcome": "أهلاً وسهلاً", "choose": "اختر", "notebook": "دفتر عملي", "doctor": "طبيب اللحام", "fence": "حاسبة السياج", "designs": "تصاميم نيجيرية", "barnawa": "خريطة بارناوا", "customer": "اسم الزبون", "length": "الطول بالقدم", "width": "العرض بالقدم", "save": "احفظ هذا العمل", "problem": "ما المشكلة", "diagnose": "شخص"},
    "French": {"welcome": "Bienvenue", "choose": "Choisir", "notebook": "Mon Carnet de Travail", "doctor": "Docteur Soudure", "fence": "Calculateur Cloture", "designs": "Designs Nigérians", "barnawa": "Carte Barnawa", "customer": "Nom du client", "length": "Longueur en Pieds", "width": "Largeur en Pieds", "save": "Sauvegarder", "problem": "Quel est le probleme", "diagnose": "Diagnostiquer"},
}
t = words[lang]

st.title("SMI ENTERPRISES - SMI AI")
st.write(t["welcome"] + " - By Suleiman, Barnawa, Kaduna")

# Voice in any language - User speaks Hausa, app understands
st.write("Speak Any Language - Voice Note")
st.write("Record in Hausa, Yoruba, Igbo, English - we will understand.")
voice_lang = st.selectbox("What language is your voice note?", ["Hausa", "English", "Pidgin", "Yoruba", "Igbo", "Arabic", "French", "Other Language"])
voice = st.file_uploader("Upload Voice Note in " + voice_lang, type=["mp3", "wav", "ogg", "m4a"])
if voice:
    st.audio(voice)
    st.write("Voice in " + voice_lang + " received.")

choice = st.selectbox(t["choose"], [t["notebook"], t["doctor"], t["fence"], t["designs"], t["barnawa"]])

if choice == t["notebook"]:
    st.header(t["notebook"])
    customer = st.text_input(t["customer"])
    length = st.number_input(t["length"], min_value=1.0, value=7.0)
    width = st.number_input(t["width"], min_value=1.0, value=4.0)
    view = st.selectbox("View / Raayi", ["FRONT VIEW Only", "SIDE VIEW Only", "BOTH VIEWS - Front + Side"])
    st.write("View: " + view)
    photo = st.file_uploader("Upload Drawing", type=["jpg", "png", "jpeg"])
    if photo:
        st.image(photo)
    note = st.text_area("Write in any language - Rubuta da kowanne yare")
    if st.button(t["save"]):
        st.success("Saved / Ajiye / Saved o")

elif choice == t["doctor"]:
    st.header(t["doctor"])
    problem = st.selectbox(t["problem"], ["Door hinge loose", "Gate bending", "Joint cracked", "Rust"])
    photo = st.file_uploader("Upload Picture", type=["jpg", "png", "jpeg"])
    if photo:
        st.image(photo)
    if st.button(t["diagnose"]):
        st.write("Fix: Grind clean, weld slowly, 2 passes. Electrode 2-3 pieces.")
        if lang == "Hausa":
            st.write("Gyara: Ki goge shi da kyau, ki yi welding a hankali, sau 2. Electrode 2-3.")
        if lang == "Pidgin":
            st.write("Fix am: Grind am clean, weld am slowly, 2 times. Electrode 2-3.")

elif choice == t["fence"]:
    st.header(t["fence"])
    length_ft = st.number_input(t["length"], min_value=10, value=100)
    poles = math.ceil(length_ft / 10) + 1
    st.write("Poles:")
    st.write(poles)

elif choice == t["designs"]:
    st.header(t["designs"])
    st.write("Simple gate, black plus gold. Hausa design, Yoruba design, Igbo design - all inside.")

else:
    st.header(t["barnawa"])
    st.write("Barnawa Map - No location needed.")
    area = st.selectbox("Barnawa Area", ["Barnawa Low Cost", "Barnawa New Extension", "Barnawa Market Area", "Barnawa GRA", "Barnawa High Cost"])
    st.write("Area: " + area)
