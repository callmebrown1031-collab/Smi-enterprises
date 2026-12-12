import streamlit as st
import math

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")
st.title("SMI ENTERPRISES - SMI AI")
st.write("By Suleiman, For The Ummah - Barnawa, Kaduna")

choice = st.selectbox("Choose", ["BARNAWA MAP - No Location Needed", "MY WORK NOTEBOOK", "WELDING DOCTOR", "FENCE CALCULATOR", "NIGERIAN DESIGNS", "HADITH", "ARABIC COURSE", "DEEN TEACHER"])

if choice == "BARNAWA MAP - No Location Needed":
    st.header("Barnawa Map - Whole Barnawa")
    st.write("No GPS. No location permission. Just choose Barnawa area.")
    st.write("How to use: 1. Choose your area. 2. Choose what you want. 3. See places.")
    area = st.selectbox("Which part of Barnawa are you?", ["Barnawa Low Cost", "Barnawa New Extension", "Barnawa Market Area", "Barnawa GRA", "Barnawa High Cost", "All Barnawa"])
    what = st.selectbox("What are you looking for?", ["All", "Welding Shop", "Welding Materials - Electrode", "Food - Okra, Market", "Mosque", "School", "Pharmacy", "Mechanic", "Tailor"])
    st.write("---")
    # Barnawa Places - Saved inside app, no internet GPS needed
    if "barnawa_places" not in st.session_state:
        st.session_state.barnawa_places = [
            {"name": "Barnawa Modern Market", "type": "Food - Okra, Market", "area": "Barnawa Market Area", "info": "Main market in Barnawa. Open 7am to 7pm daily. Okra, pepper, food stuff."},
            {"name": "Barnawa Central Mosque", "type": "Mosque", "area": "Barnawa Market Area", "info": "Central mosque for Jumuah and daily prayers."},
            {"name": "Suleiman Welding Shop", "type": "Welding Shop", "area": "Barnawa Low Cost", "info": "Door, gate, fence, window. Kaduna style."},
            {"name": "Barnawa Electrode Shop", "type": "Welding Materials - Electrode", "area": "Barnawa Market Area", "info": "Electrode, rods, grinding disc, welding machine."},
            {"name": "Barnawa Low Cost Primary School", "type": "School", "area": "Barnawa Low Cost", "info": "Primary school for children."},
            {"name": "Barnawa Pharmacy", "type": "Pharmacy", "area": "Barnawa New Extension", "info": "Drugs and first aid."},
            {"name": "Mama Okra Shop", "type": "Food - Okra, Market", "area": "Barnawa Low Cost", "info": "Fresh okra every morning."},
            {"name": "Barnawa Mechanic Village", "type": "Mechanic", "area": "Barnawa High Cost", "info": "Car and keke repair."},
            {"name": "Barnawa Tailor Shop", "type": "Tailor", "area": "Barnawa GRA", "info": "Sewing for men and women."},
        ]
    # Filter
    results = st.session_state.barnawa_places
    if area != "All Barnawa":
        results = [p for p in results if p["area"] == area]
    if what != "All":
        results = [p for p in results if p["type"] == what]
    st.write("Found in " + area + ": " + str(len(results)))
    for p in results:
        st.write("Name: " + p["name"])
        st.write("Type: " + p["type"])
        st.write("Area: " + p["area"])
        st.write("Info: " + p["info"])
        st.write("---")
    st.write("---")
    st.subheader("Add A New Barnawa Place - You Know It, Add It")
    st.write("You know Barnawa more than Google. Add shop you know.")
    new_name = st.text_input("Name of Place")
    new_type = st.selectbox("Type of Place", ["Welding Shop", "Welding Materials - Electrode", "Food - Okra, Market", "Mosque", "School", "Pharmacy", "Mechanic", "Tailor", "Other"])
    new_area = st.selectbox("Area", ["Barnawa Low Cost", "Barnawa New Extension", "Barnawa Market Area", "Barnawa GRA", "Barnawa High Cost"])
    new_info = st.text_area("What do they do there? Example: Sells electrode cheap")
    new_photo = st.file_uploader("Upload Picture", type=["jpg", "png", "jpeg"])
    if new_photo:
        st.image(new_photo)
    if st.button("Add This Barnawa Place"):
        if new_name:
            st.session_state.barnawa_places.append({"name": new_name, "type": new_type, "area": new_area, "info": new_info})
            st.success("Added! Now everyone in Barnawa can find it.")
        else:
            st.write("Write name first.")
    st.write("---")
    st.write("Barnawa Streets To Know:")
    st.write("1. Barnawa Market Road - Market area")
    st.write("2. Barnawa Low Cost Road")
    st.write("3. Barnawa New Extension Road")
    st.write("4. Kaduna - Kafanchan Road - Enters Barnawa")

elif choice == "MY WORK NOTEBOOK":
    st.header("My Work Notebook")
    st.write("Voice + Draw + Measure - Front View, Side View, Both Views")
    customer = st.text_input("Customer name")
    length = st.number_input("Length in Feet", min_value=1.0, value=7.0)
    width = st.number_input("Width in Feet", min_value=1.0, value=4.0)
    view = st.selectbox("View", ["FRONT VIEW Only", "SIDE VIEW Only", "BOTH VIEWS - Front + Side"])
    st.write("View chosen: " + view)
    photo = st.file_uploader("Upload Drawing", type=["jpg", "png", "jpeg"])
    if photo:
        st.image(photo)

elif choice == "WELDING DOCTOR":
    st.header("Welding Doctor")
    st.write("Upload broken door picture, I tell you fix.")

elif choice == "FENCE CALCULATOR":
    st.header("Fence Calculator")
    length_ft = st.number_input("Length in Feet", min_value=10, value=100)
    poles = math.ceil(length_ft / 10) + 1
    st.write("Poles:")
    st.write(poles)

elif choice == "NIGERIAN DESIGNS":
    st.header("Nigerian Designs - Kaduna")
    st.write("Simple gate, black plus gold.")

elif choice == "HADITH":
    st.header("Kutub Al-Sittah")

elif choice == "ARABIC COURSE":
    st.header("Arabic Course")
    st.markdown("# وَلَد - WALAD - A Boy")
    st.markdown("# قِطّ - QITT - A Cat")

elif choice == "DEEN TEACHER":
    st.header("Deen Teacher")
    st.write("Night Dhikr, Salah, Suratul Mulk")

else:
    st.header("SMI Places")
    st.write("Barnawa Places")
