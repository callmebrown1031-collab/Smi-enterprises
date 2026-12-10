import streamlit as st

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")
st.title("SMI ENTERPRISES - SMI AI")
st.write("Deen + Quran Teacher + Internet Guru")
st.write("By Suleiman, For The Ummah")

name = st.text_input("Assalamu Alaikum, what is your name?")
if name:
    st.success(f"Welcome, {name}!")

choice = st.selectbox("Choose...", ["QURAN TEACHER", "DEEN TEACHER", "INTERNET GURU"])

if choice == "QURAN TEACHER":
    st.header("Learn Quran - See The Letters")
    st.write("Look at the Arabic letter. Say it loud.")

    day = st.selectbox("Choose Day", ["Day 1", "Day 2"])

    if day == "Day 1":
        lessons = [("Alif", "ا", "A"), ("Baa", "ب", "B"), ("Taa", "ت", "T"), ("Thaa", "ث", "Th - like Think")]
    else:
        lessons = [("Jeem", "ج", "J"), ("Haa", "ح", "H - deep from throat"), ("Khaa", "خ", "Kh"), ("Daal", "د", "D")]

    for eng, arabic, sound in lessons:
        st.markdown(f"### {eng} - {arabic}")
        st.markdown(f"# {arabic}")
        st.write(f"Sound: {sound}")
        st.write("---")

    st.success("Practice: Write each letter 5 times in your book.")

elif choice == "DEEN TEACHER":
    st.header("Deen Teacher")
    st.write("Daily Dua: Bismillahi Tawakkaltu Alallah.")
    st.write("Meaning: In the name of Allah, I trust in Allah.")

else:
    st.header("Internet Guru")
    st.write("Today's Tip: Post 1 video every day. Consistency beats talent.")
