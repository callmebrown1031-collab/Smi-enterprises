import streamlit as st
import math

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")

st.header("What language should I speak to you?")
lang = st.selectbox("Choose Language", ["Hausa", "English", "Pidgin", "Yoruba", "Igbo"])

D = {}
D["English"] = {"welcome": "Welcome", "by": "By Suleiman, Barnawa, Kaduna", "choose": "Choose", "notebook": "My Work Notebook", "doctor": "Welding Doctor", "fence": "Fence Calculator", "designs": "Nigerian Designs", "barnawa": "Barnawa Map", "customer": "Customer name", "phone": "Customer phone", "what_work": "What work", "voice": "Voice Note", "length": "Length in Feet", "width": "Width in Feet", "height": "Height in Feet", "view_label": "Which view", "front": "FRONT VIEW Only", "side": "SIDE VIEW Only", "both": "BOTH VIEWS Front plus Side", "upload_draw": "Upload Drawing", "note": "Write note", "save": "Save This Job", "saved": "Saved", "need_name": "Write customer name first", "my_jobs": "My Saved Jobs", "problem": "What is problem", "upload_broken": "Upload Picture of Broken Place", "diagnose": "Diagnose", "fix": "Fix: Grind clean, weld slowly, 2 passes. Electrode 2-3.", "fence_length": "Length of Fence in Feet", "poles": "Poles needed", "total_pipes": "Total Pipes", "design_text": "Simple gate, black plus gold, strong hinges. Kaduna style.", "barnawa_text": "Barnawa Map - No location needed. Just choose area.", "barnawa_area": "Which part of Barnawa", "name_q": "What is your name", "hello": "Hello"}
D["Hausa"] = {"welcome": "Barka da zuwa", "by": "Na Suleiman, Barnawa, Kaduna", "choose": "Zaba", "notebook": "Littafin Aikina", "doctor": "Likitancin Welding", "fence": "Kididdigar Shinge", "designs": "Zane na Najeriya", "barnawa": "Taswirar Barnawa", "customer": "Sunan Customer", "phone": "Wayar Customer", "what_work": "Wane aiki", "voice": "Sautin Murya", "length": "Tsawon a Feet", "width": "Fadi a Feet", "height": "Tsayi a Feet", "view_label": "Wane raayi", "front": "FRONT VIEW Kadai", "side": "SIDE VIEW Kadai", "both": "VIEWS BIYU Front plus Side", "upload_draw": "Ajiye Zanenka", "note": "Rubuta bayani", "save": "Ajiye Wannan Aikin", "saved": "An Ajiye", "need_name": "Rubuta sunan customer da farko", "my_jobs": "Ayyukana Da Ka Ajiye", "problem": "Menene matsalar", "upload_broken": "Ajiye Hoton Wurin Da Ya Karye", "diagnose": "Gano Matsala", "fix": "Gyara: Ka goge shi da kyau, ka yi welding a hankali, sau 2. Electrode 2-3.", "fence_length": "Tsawon Shinge a Feet", "poles": "Poles da ake bukata", "total_pipes": "Jimillar Pipes", "design_text": "Gate mai sauki, baki da zinariya, hinge mai karfi. Salon Kaduna.", "barnawa_text": "Taswirar Barnawa - Ba a bukatar location. Kawai zabi yanki.", "barnawa_area": "Wane bangare na Barnawa", "name_q": "Menene sunanka", "hello": "Sannu"}
D["Pidgin"] = {"welcome": "Welcome o", "by": "By Suleiman, Barnawa, Kaduna", "choose": "Choose", "notebook": "My Work Book", "doctor": "Welding Doctor", "fence": "Fence Calculator", "designs": "Naija Designs", "barnawa": "Barnawa Map", "customer": "Customer name", "phone": "Customer phone", "what_work": "Wetin be the work", "voice": "Voice Note", "length": "Length for Feet", "width": "Width for Feet", "height": "Height for Feet", "view_label": "Which view", "front": "FRONT VIEW Only", "side": "SIDE VIEW Only", "both": "BOTH VIEWS Front plus Side", "upload_draw": "Upload Drawing", "note": "Write note", "save": "Save This Work", "saved": "Don Save", "need_name": "Abeg write customer name first", "my_jobs": "My Saved Works", "problem": "Wetin spoil", "upload_broken": "Upload Picture of Place Wey Spoil", "diagnose": "Check am", "fix": "Fix am: Grind am clean, weld am slowly, 2 times. Electrode 2-3.", "fence_length": "Length of Fence for Feet", "poles": "Poles wey you need", "total_pipes": "Total Pipes", "design_text": "Simple gate, black plus gold, strong hinge. Kaduna style.", "barnawa_text": "Barnawa Map - No location needed. Just choose area.", "barnawa_area": "Which part of Barnawa", "name_q": "Wetin be your name", "hello": "How far"}
D["Yoruba"] = {"welcome": "E ku ise", "by": "Lati odo Suleiman, Barnawa, Kaduna", "choose": "Yan", "notebook": "Iwe Ise Mi", "doctor": "Dokita Welding", "fence": "Fence Calculator", "designs": "Apere Naijiria", "barnawa": "Maapu Barnawa", "customer": "Oruko Customer", "phone": "Nomba Customer", "what_work": "Ise wo", "voice": "Ohun Voice Note", "length": "Gigun ni Feet", "width": "Fife ni Feet", "height": "Giga ni Feet", "view_label": "Iwo wo", "front": "FRONT VIEW Nikan", "side": "SIDE VIEW Nikan", "both": "IWO MEJEEJI Front plus Side", "upload_draw": "Gbe Apere Soke", "note": "Ko akosile", "save": "Fi Ise Yi Pamo", "saved": "Ti Pamo", "need_name": "Ko oruko customer ni akoko", "my_jobs": "Awon Ise Mi Ti Mo Pamo", "problem": "Kini Isoro", "upload_broken": "Gbe Aworan Ibi Ti O Baje Soke", "diagnose": "Sayewo", "fix": "Se atunse: Fo o mo, se welding lora, igba 2. Electrode 2-3.", "fence_length": "Gigun Fence ni Feet", "poles": "Poles ti o nilo", "total_pipes": "Lapapo Pipes", "design_text": "Gate ti o rorun, dudu ati wura, hinge ti o lagbara. Ara Kaduna.", "barnawa_text": "Maapu Barnawa - Ko nilo location. Yan agbegbe nikan.", "barnawa_area": "Apa wo ni Barnawa", "name_q": "Kini oruko re", "hello": "Bawo"}
D["Igbo"] = {"welcome": "Nnoo", "by": "Site na Suleiman, Barnawa, Kaduna", "choose": "Horo", "notebook": "Akwukwo Oru M", "doctor": "Dokita Welding", "fence": "Fence Calculator", "designs": "Nhazi Naijiria", "barnawa": "Map Barnawa", "customer": "Aha Customer", "phone": "Nomba Customer", "what_work": "Kedu oru", "voice": "Olu Voice Note", "length": "Ogologo na Feet", "width": "Obosara na Feet", "height": "Ogologo elu na Feet", "view_label": "Kedu nlele", "front": "FRONT VIEW Naanị", "side": "SIDE VIEW Naanị", "both": "NLELE ABUO Front plus Side", "upload_draw": "Bulite Ihe Osise", "note": "Dee ihe", "save": "Chekwa Oru A", "saved": "Echekwala", "need_name": "Biko dee aha customer mbu", "my_jobs": "Oru M Echekwara", "problem": "Gini bu nsogbu", "upload_broken": "Bulite Foto Ebe Mebiri", "diagnose": "Choputa", "fix": "Dozie: Ghichaa ya nke oma, weld nwayo nwayo, ugboro 2. Electrode 2-3.", "fence_length": "Ogologo Fence na Feet", "poles": "Poles achoro", "total_pipes": "Ngukota Pipes", "design_text": "Gate di mfe, oji na ola edo, hinge siri ike. Udi Kaduna.", "barnawa_text": "Map Barnawa - Achoghi location. Horo mpaghara naani.", "barnawa_area": "Kedu akuku Barnawa", "name_q": "Gini bu aha gi", "hello": "Ndewo"}

t = D[lang]
st.title("SMI ENTERPRISES - SMI AI")
st.write(t["welcome"] + " - " + t["by"])
name = st.text_input(t["name_q"])
if name:
    st.success(t["hello"] + " " + name)
choice = st.selectbox(t["choose"], [t["notebook"], t["doctor"], t["fence"], t["designs"], t["barnawa"]])
if choice == t["notebook"]:
    st.header(t["notebook"])
    if "jobs" not in st.session_state:
        st.session_state.jobs = []
    customer = st.text_input(t["customer"])
    phone = st.text_input(t["phone"])
    job_type = st.selectbox(t["what_work"], ["Door", "Gate", "Fence", "Square Box", "Window"])
    st.write(t["voice"])
    voice = st.file_uploader(t["voice"], type=["mp3", "wav", "ogg", "m4a"])
    if voice:
        st.audio(voice)
    length = st.number_input(t["length"], min_value=1.0, value=7.0)
    width = st.number_input(t["width"], min_value=1.0, value=4.0)
    height = st.number_input(t["height"], min_value=1.0, value=5.0)
    view = st.selectbox(t["view_label"], [t["front"], t["side"], t["both"]])
    if view == t["front"]:
        photo = st.file_uploader(t["upload_draw"], type=["jpg", "png", "jpeg"], key="f")
        if photo:
            st.image(photo)
    elif view == t["side"]:
        photo = st.file_uploader(t["upload_draw"], type=["jpg", "png", "jpeg"], key="s")
        if photo:
            st.image(photo)
    else:
        col1, col2 = st.columns(2)
        with col1:
            p1 = st.file_uploader(t["front"], type=["jpg", "png", "jpeg"], key="f2")
            if p1:
                st.image(p1)
        with col2:
            p2 = st.file_uploader(t["side"], type=["jpg", "png", "jpeg"], key="s2")
            if p2:
                st.image(p2)
    note = st.text_area(t["note"])
    if st.button(t["save"]):
        if customer:
            st.session_state.jobs.append(customer)
            st.success(t["saved"])
        else:
            st.write(t["need_name"])
    st.write(t["my_jobs"])
    for j in st.session_state.jobs:
        st.write(j)
elif choice == t["doctor"]:
    st.header(t["doctor"])
    problem = st.selectbox(t["problem"], ["Door hinge", "Gate bending", "Joint cracked", "Rust"])
    photo = st.file_uploader(t["upload_broken"], type=["jpg", "png", "jpeg"])
    if photo:
        st.image(photo)
    if st.button(t["diagnose"]):
        st.write(t["fix"])
elif choice == t["fence"]:
    st.header(t["fence"])
    length_ft = st.number_input(t["fence_length"], min_value=10, value=100)
    poles = math.ceil(length_ft / 10) + 1
    st.write(t["poles"])
    st.write(poles)
    st.write(t["total_pipes"])
    st.write(poles + math.ceil(length_ft * 2 / 20))
elif choice == t["designs"]:
    st.header(t["designs"])
    st.write(t["design_text"])
else:
    st.header(t["barnawa"])
    st.write(t["barnawa_text"])
    area = st.selectbox(t["barnawa_area"], ["Barnawa Low Cost", "Barnawa New Extension", "Barnawa Market Area", "Barnawa GRA", "Barnawa High Cost"])
    st.write(area)
