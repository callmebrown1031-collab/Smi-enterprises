import streamlit as st
import math

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")
st.title("SMI ENTERPRISES - SMI AI")
st.write("By Suleiman, For The Ummah - Kaduna, Nigeria")

choice = st.selectbox("Choose", ["MY WORK NOTEBOOK - Voice + Draw + Measure", "WELDING DOCTOR", "FENCE CALCULATOR", "NIGERIAN DESIGNS", "HADITH", "ARABIC COURSE", "DEEN TEACHER", "SMI PLACES"])

if choice == "MY WORK NOTEBOOK - Voice + Draw + Measure":
    st.header("My Work Notebook")
    if "jobs" not in st.session_state:
        st.session_state.jobs = []

    customer = st.text_input("Customer name - Example: Mallam Musa")
    phone = st.text_input("Customer phone")
    job_type = st.selectbox("What work?", ["Door", "Gate", "Fence", "Square Box", "Window Protector", "Other"])

    st.subheader("1. Talk - Voice Note")
    voice = st.audio_input("Record Voice Note - Tell me what customer wants")
    if voice:
        st.audio(voice)
        st.write("Voice saved.")

    st.subheader("2. Type - Length and Width")
    length = st.number_input("Length in Feet", min_value=1.0, value=7.0)
    width = st.number_input("Width in Feet", min_value=1.0, value=4.0)
    height = st.number_input("Height in Feet", min_value=1.0, value=5.0)
    st.write("You wrote: " + str(length) + "ft x " + str(width) + "ft, Height " + str(height) + "ft")

    st.subheader("3. Draw - Choose View")
    view = st.selectbox("Which view do you want to draw?", ["FRONT VIEW Only", "SIDE VIEW Only", "BOTH VIEWS - Front + Side"])

    if view == "FRONT VIEW Only":
        st.write("FRONT VIEW - Draw what you see from front.")
        st.write("Example: Door from front - you see height and width.")
        st.write("Write meters: Height on side, Width on top.")
        front_photo = st.camera_input("Snap Your FRONT VIEW Drawing")
        if front_photo:
            st.image(front_photo)
            st.write("Front View saved.")
        try:
            from streamlit_drawable_canvas import st_canvas
            st.write("Or draw Front View on screen:")
            canvas_front = st_canvas(fill_color="rgba(255, 165, 0, 0.3)", stroke_width=3, stroke_color="#000000", background_color="#ffffff", height=300, width=400, drawing_mode="freedraw", key="front_canvas")
        except:
            st.write("Use Snap above for now.")

    elif view == "SIDE VIEW Only":
        st.write("SIDE VIEW - Draw what you see from side.")
        st.write("Example: Square box from side - you see depth and height.")
        st.write("Write meters: Depth on side, Height on top.")
        side_photo = st.camera_input("Snap Your SIDE VIEW Drawing")
        if side_photo:
            st.image(side_photo)
            st.write("Side View saved.")
        try:
            from streamlit_drawable_canvas import st_canvas
            st.write("Or draw Side View on screen:")
            canvas_side = st_canvas(fill_color="rgba(0, 200, 0, 0.3)", stroke_width=3, stroke_color="#000000", background_color="#ffffff", height=300, width=400, drawing_mode="freedraw", key="side_canvas")
        except:
            st.write("Use Snap above for now.")

    else:
        st.write("BOTH VIEWS - Front + Side Together")
        st.write("Left = FRONT VIEW, Right = SIDE VIEW")
        st.write("Good for Square Box, Gate, Door that is sloppy.")
        col1, col2 = st.columns(2)
        with col1:
            st.write("FRONT VIEW")
            st.write("Height: " + str(height) + "ft, Width: " + str(width) + "ft")
            front_both = st.camera_input("Snap FRONT VIEW")
            if front_both:
                st.image(front_both)
        with col2:
            st.write("SIDE VIEW")
            st.write("Height: " + str(height) + "ft, Depth: " + str(length) + "ft")
            side_both = st.camera_input("Snap SIDE VIEW")
            if side_both:
                st.image(side_both)
        try:
            from streamlit_drawable_canvas import st_canvas
            st.write("Or draw Both on screen:")
            colA, colB = st.columns(2)
            with colA:
                st.write("Draw Front Here")
                c1 = st_canvas(fill_color="rgba(255, 165, 0, 0.3)", stroke_width=3, stroke_color="#000000", background_color="#ffffff", height=250, width=300, drawing_mode="freedraw", key="both_front")
            with colB:
                st.write("Draw Side Here")
                c2 = st_canvas(fill_color="rgba(0, 200, 0, 0.3)", stroke_width=3, stroke_color="#000000", background_color="#ffffff", height=250, width=300, drawing_mode="freedraw", key="both_side")
        except:
            st.write("Use Snap above for now.")

    st.subheader("4. Write Note")
    note = st.text_area("Write anything - Example: Customer wants black + gold, delivery Friday")
    if st.button("Save This Job"):
        if customer:
            st.session_state.jobs.append({"customer": customer, "type": job_type, "view": view, "length": length, "width": width, "height": height, "note": note})
            st.success("Saved! Job for " + customer + " - " + view)
        else:
            st.write("Please write customer name first.")
    st.write("---")
    st.subheader("My Saved Jobs")
    for j in st.session_state.jobs:
        st.write(j["customer"] + " - " + j["type"] + " - " + j["view"] + " - " + str(j["length"]) + "ft x " + str(j["width"]) + "ft x " + str(j["height"]) + "ft")
        st.write("Note: " + j["note"])
        st.write("---")

elif choice == "WELDING DOCTOR":
    st.header("Welding Doctor")
    st.write("Snap broken door, I tell you fix.")
    problem = st.selectbox("Problem?", ["Door hinge loose", "Gate bending", "Joint cracked", "Rust"])
    photo = st.camera_input("Snap Broken Place")
    if photo:
        st.image(photo)
    if st.button("Diagnose"):
        st.write("Fix: Grind clean, weld slowly, 2 passes. Electrode 2-3 pieces.")

elif choice == "FENCE CALCULATOR":
    st.header("Fence Calculator")
    length_ft = st.number_input("Length in Feet", min_value=10, value=100)
    poles = math.ceil(length_ft / 10) + 1
    st.write("Poles: " + str(poles))

elif choice == "NIGERIAN DESIGNS":
    st.header("Nigerian Designs - Kaduna")
    st.write("Simple gate, black + gold, strong hinges.")

elif choice ==
