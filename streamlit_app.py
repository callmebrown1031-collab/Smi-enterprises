import streamlit as st
import requests

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")
st.title("SMI ENTERPRISES - SMI AI")
st.write("Deen plus Quran Teacher plus Internet Guru plus Kutub Al-Sittah plus Places Near You")
st.write("By Suleiman, For The Ummah")

name = st.text_input("Assalamu Alaikum, what is your name?")
if name:
    st.success("Welcome, " + name)

choice = st.selectbox("Choose Lesson", ["HADITH - KUTUB AL-SITTAH", "ARABIC COURSE - FROM ALIF TO QURAN", "DEEN TEACHER", "INTERNET GURU", "SMI PLACES - FIND NEAR YOU"])

if choice == "SMI PLACES - FIND NEAR YOU":
    st.header("SMI Places - Find Near You")
    st.write("Made by people, not only Google. If you know a place, add it.")
    if "places" not in st.session_state:
        st.session_state.places = [
            {"name": "Suleiman Welding Shop", "type": "Welding", "area": "Abuja", "desc": "Welding and fabrication, gate, windows, iron work"},
            {"name": "Mama Okra Shop", "type": "Food - Okra", "area": "Abuja", "desc": "Fresh okra, pepper, vegetables every morning"},
            {"name": "Electrode Shop", "type": "Welding Materials", "area": "Abuja", "desc": "Electrode, welding rods, grinding disc"},
        ]
    st.write("---")
    st.subheader("1. Search A Place")
    search_place = st.text_input("What are you looking for? Example: welding, okra, electrode")
    area_search = st.text_input("Your area? Example: Abuja, Gwagwalada, Kubwa")
    if search_place:
        found = [p for p in st.session_state.places if search_place.lower() in p["name"].lower() or search_place.lower() in p["type"].lower() or search_place.lower() in p["desc"].lower()]
        st.write("Found: " + str(len(found)))
        for p in found:
            st.write("Name: " + p["name"])
            st.write("Type: " + p["type"])
            st.write("Area: " + p["area"])
            st.write("Info: " + p["desc"])
            st.write("---")
    else:
        st.write("All Places:")
        for p in st.session_state.places:
            st.write("Name: " + p["name"])
            st.write("Type: " + p["type"])
            st.write("Area: " + p["area"])
            st.write("Info: " + p["desc"])
            st.write("---")
    st.write("---")
    st.subheader("2. Add A New Place - Use Your Phone Location")
    st.write("Go to the place, snap picture, add it here.")
    st.write("For location: Open Google Maps on your phone, copy the area name, paste here. Example: Kubwa, Abuja")
    new_name = st.text_input("Name of Place")
    new_type = st.selectbox("Type", ["Welding", "Welding Materials", "Food - Okra", "Food - Market", "Tailor", "Mechanic", "Pharmacy", "Mosque", "School", "Other"])
    new_area = st.text_input("Area / Location - Example: Kubwa, Abuja")
    new_desc = st.text_area("What do they sell or do there?")
    photo = st.camera_input("Snap Picture of The Place")
    if photo:
        st.image(photo)
    if st.button("Add This Place"):
        if new_name and new_area:
            st.session_state.places.append({"name": new_name, "type": new_type, "area": new_area, "desc": new_desc})
            st.success("Added! Now people can find " + new_name)
        else:
            st.write("Please write Name and Area first.")

elif choice == "HADITH - KUTUB AL-SITTAH":
    st.header("Kutub Al-Sittah - The Six Books")
    book = st.selectbox("Choose Book", ["Sahih Al-Bukhari", "Sahih Muslim", "Sunan Abu Dawud", "Jami At-Tirmidhi", "Sunan An-Nasai", "Sunan Ibn Majah"])
    urls = {
        "Sahih Al-Bukhari": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-bukhari.json",
        "Sahih Muslim": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-muslim.json",
        "Sunan Abu Dawud": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-abudawud.json",
        "Jami At-Tirmidhi": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-tirmidhi.json",
        "Sunan An-Nasai": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-nasai.json",
        "Sunan Ibn Majah": "https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/eng-ibnmajah.json",
    }
    key = book.replace(" ", "_")
    if key not in st.session_state:
        with st.spinner("Loading " + book):
            data = requests.get(urls[book]).json()
            st.session_state[key] = data["hadiths"]
    all_hadith = st.session_state[key]
    search = st.text_input("Search Hadith")
    if search:
        results = [h for h in all_hadith if search.lower() in h["text"].lower()]
    else:
        results = all_hadith
    st.write("Found: " + str(len(results)) + " Hadith in " + book)
    if "num" not in st.session_state:
        st.session_state.num = 0
    col1, col2 = st.columns(2)
    if col1.button("Previous"):
        st.session_state.num = max(0, st.session_state.num - 1)
    if col2.button("Next Hadith"):
        st.session_state.num = min(len(results)-1, st.session_state.num + 1)
    if results:
        h = results[st.session_state.num]
        st.write(book + " - Hadith No: " + str(h["hadithnumber"]))
        st.write(h["text"])
        st.write("---")

elif choice == "ARABIC COURSE - FROM ALIF TO QURAN":
    st.header("Arabic Course - From Alif To Quran")
    level = st.selectbox("Choose Level", ["Level 1 - All Letters Alif To Ya", "Level 2 - Vowels Fatha Kasra Damma", "Level 3 - Sukun Tanween Shadda", "Level 4 - Joining Letters - 2 and 3 Letter Words", "Level 5 - Words - Boy Cat Dog", "Level 6 - Read Quran"])
    if level == "Level 1 - All Letters Alif To Ya":
        letters = [("Alif", "ا", "A"), ("Baa", "ب", "B"), ("Taa", "ت", "T"), ("Thaa", "ث", "Th"), ("Jeem", "ج", "J"), ("Haa", "ح", "H Deep"), ("Khaa", "خ", "Kh"), ("Daal", "د", "D"), ("Dhaal", "ذ", "Dh"), ("Raa", "ر", "R"), ("Zaa", "ز", "Z"), ("Seen", "س", "S"), ("Sheen", "ش", "Sh"), ("Saad", "ص", "S Heavy"), ("Daad", "ض", "D Heavy"), ("Taa", "ط", "T Heavy"), ("Dhaa", "ظ", "Dh Heavy"), ("Ain", "ع", "A Deep"), ("Ghain", "غ", "Gh"), ("Faa", "ف", "F"), ("Qaaf", "ق", "Q"), ("Kaaf", "ك", "K"), ("Laam", "ل", "L"), ("Meem", "م", "M"), ("Noon", "ن", "N"), ("Waw", "و", "W"), ("Haa", "ه", "H Light"), ("Yaa", "ي", "Y")]
        for eng, arabic, sound in letters:
            st.markdown("### " + eng + " - " + arabic)
            st.markdown("# " + arabic)
            st.write("Sound: " + sound)
            st.write("---")
    elif level == "Level 2 - Vowels Fatha Kasra Damma":
        st.markdown("# بَ - BA")
        st.markdown("# بِ - BI")
        st.markdown("# بُ - BU")
    elif level == "Level 3 - Sukun Tanween Shadda":
        st.markdown("# أَبْ - AB")
        st.markdown("# بًا - BAN")
        st.markdown("# أَللَّه - ALLAH")
    elif level == "Level 4 - Joining Letters - 2 and 3 Letter Words":
        st.markdown("# بَاب - BAAB - Door")
        st.markdown("# نُور - NOOR - Light")
        st.markdown("# كَتَبَ - KATABA - He wrote")
    elif level == "Level 5 - Words - Boy Cat Dog":
        st.markdown("# وَلَد - WALAD - A Boy")
        st.markdown("# قِطّ - QITT - A Cat")
        st.markdown("# كَلْب - KALB - A Dog")
    else:
        st.write("Start with Al-Fatiha")
        st.write("1. Bismillahir Rahmanir Raheem")
        st.write("2. Alhamdu Lillahi Rabbil Alameen")

elif choice == "DEEN TEACHER":
    st.header("Deen Teacher")
    topic = st.selectbox("Choose Topic", ["Night Dhikr Before Sleep", "How The Prophet Prayed - Full Guide", "Common Errors in Salah - Full List", "Daily Heart Reminder", "Suratul Mulk", "Sunnah of The Prophet"])
    if topic == "Night Dhikr Before Sleep":
        st.write("Subhanallah - 33 times")
        st.write("Alhamdulillah - 33 times")
        st.write("Allahu Akbar - 33 times")
    elif topic == "How The Prophet Prayed - Full Guide":
        st.write("Pray As The Prophet Prayed - Follow steps slowly")
    elif topic == "Common Errors in Salah - Full List":
        st.write("1. Praying without Wudu. 2. Rushing. 3. Looking around.")
    elif topic == "Daily Heart Reminder":
        st.write("Do not chase, do not beg, do not force connections.")
    elif topic == "Suratul Mulk":
        st.write("Surah Al-Mulk - Read every night before sleep.")
    else:
        st.write("1. Smile. 2. Start with Bismillah. 3. Use Miswak.")

else:
    st.header("Internet Guru")
    topic = st.selectbox("Choose Lesson", ["What is The Internet", "How To Stay Safe Online", "How To Make Money Online", "How To Use AI", "How To Create Content"])
    if topic == "What is The Internet":
        st.write("Internet is phones plus computers connected.")
    elif topic == "How To Stay Safe Online":
        st.write("1. Never share password. 2. Do not click strange links.")
    elif topic == "How To Make Money Online":
        st.write("1. Sell on WhatsApp. 2. Post daily. 3. Teach what you know.")
    elif topic == "How To Use AI":
        st.write("Ask clear question.")
    else:
        st.write("1. Pick 1 topic. 2. Make 1 video a day.")
