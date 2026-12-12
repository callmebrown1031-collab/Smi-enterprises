import streamlit as st
import math

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")
st.title("SMI ENTERPRISES - SMI AI")
st.write("By Suleiman, For The Ummah - Kaduna, Nigeria")

choice = st.selectbox("Choose", ["MY WORK NOTEBOOK", "WELDING DOCTOR", "FENCE CALCULATOR", "NIGERIAN DESIGNS", "HADITH", "ARABIC COURSE", "DEEN TEACHER", "SMI PLACES"])

if choice == "MY WORK NOTEBOOK":
    st.header("My Work Notebook")
    if "jobs" not in st.session_state:
        st.session_state.jobs = []
    customer = st.text_input("Customer name")
    phone = st.text_input("Customer phone")
    job_type = st.selectbox("What work", ["Door", "Gate", "Fence", "Square Box", "Window Protector", "Other"])
    st.subheader("1. Talk - Voice Note")
    st.write("Record voice with your phone recorder, then upload here. No permission problem.")
    voice = st.file_uploader("Upload Voice Note", type=["mp3", "wav", "ogg", "m4a"])
    if voice:
        st.audio(voice)
    st.subheader("2. Type - Length and Width")
    length = st.number_input("Length in Feet", min_value=1.0, value=7.0)
    width = st.number_input("Width in Feet", min_value=1.0, value=4.0)
    height = st.number_input("Height in Feet", min_value=1.0, value=5.0)
    st.subheader("3. Draw - Choose View")
    view = st.selectbox("Which view", ["FRONT VIEW Only", "SIDE VIEW Only", "BOTH VIEWS - Front + Side"])
    if view == "FRONT VIEW Only":
        st.write("FRONT VIEW - Draw on paper, snap with phone camera, upload here")
        front_photo = st.file_uploader("Upload FRONT VIEW Drawing", type=["jpg", "png", "jpeg"])
        if front_photo:
            st.image(front_photo)
    elif view == "SIDE VIEW Only":
        st.write("SIDE VIEW - Draw on paper, snap with phone camera, upload here")
        side_photo = st.file_uploader("Upload SIDE VIEW Drawing", type=["jpg", "png", "jpeg"])
        if side_photo:
            st.image(side_photo)
    else:
        st.write("BOTH VIEWS - Front + Side Together")
        col1, col2 = st.columns(2)
        with col1:
            st.write("FRONT VIEW")
            front_both = st.file_uploader("Upload FRONT VIEW", type=["jpg", "png", "jpeg"], key="front")
            if front_both:
                st.image(front_both)
        with col2:
            st.write("SIDE VIEW")
            side_both = st.file_uploader("Upload SIDE VIEW", type=["jpg", "png", "jpeg"], key="side")
            if side_both:
                st.image(side_both)
    st.subheader("4. Write Note")
    note = st.text_area("Write anything")
    if st.button("Save This Job"):
        if customer:
            st.session_state.jobs.append({"customer": customer, "type": job_type, "view": view, "length": length, "width": width, "height": height, "note": note})
            st.success("Saved")
        else:
            st.write("Please write customer name first")
    st.write("My Saved Jobs")
    for j in st.session_state.jobs:
        st.write(j["customer"])
        st.write(j["type"])
        st.write(j["view"])
        st.write(j["note"])

elif choice == "WELDING DOCTOR":
    st.header("Welding Doctor")
    problem = st.selectbox("Problem", ["Door hinge loose", "Gate bending", "Joint cracked", "Rust"])
    st.write("Snap broken place with your phone camera, then upload here")
    photo = st.file_uploader("Upload Picture of Broken Place", type=["jpg", "png", "jpeg"])
    if photo:
        st.image(photo)
    if st.button("Diagnose"):
        st.write("Fix: Grind clean, weld slowly, 2 passes. Electrode 2-3 pieces.")

elif choice == "FENCE CALCULATOR":
    st.header("Fence Calculator")
    length_ft = st.number_input("Length in Feet", min_value=10, value=100)
    poles = math.ceil(length_ft / 10) + 1
    st.write("Poles:")
    st.write(poles)
    st.write("Total Pipes:")
    st.write(poles + math.ceil(length_ft * 2 / 20))

elif choice == "NIGERIAN DESIGNS":
    st.header("Nigerian Designs - Kaduna")
    st.write("Simple gate, black plus gold, strong hinges.")

elif choice == "HADITH":
    st.header("Kutub Al-Sittah")
    st.write("Hadith section")

elif choice == "ARABIC COURSE":
    st.header("Arabic Course")
    st.markdown("# وَلَد - WALAD - A Boy")
    st.markdown("# قِطّ - QITT - A Cat")
    st.markdown("# بَاب - BAAB - Door")

elif choice == "DEEN TEACHER":
    st.header("Deen Teacher")
    st.write("Night Dhikr, Salah, Suratul Mulk")

else:
    st.header("SMI Places")
    st.write("Add your welding shop here.")
