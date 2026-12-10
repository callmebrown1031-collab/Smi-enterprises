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
    day = st.selectbox("Choose Day", ["Day 1", "Day 2"])
    if day == "Day 1":
        lessons = [("Alif", "ا", "A"), ("Baa", "ب", "B"), ("Taa", "ت", "T"), ("Thaa", "ث", "Th - like Think")]
    else:
        lessons = [("Jeem", "ج", "J"), ("Haa", "ح", "H - deep"), ("Khaa", "خ", "Kh"), ("Daal", "د", "D")]
    for eng, arabic, sound in lessons:
        st.markdown(f"### {eng} - {arabic}")
        st.markdown(f"# {arabic}")
        st.write(f"Sound: {sound}")
        st.write("---")

elif choice == "DEEN TEACHER":
    st.header("Deen Teacher")
    topic = st.selectbox("Choose Topic", ["5 Common Errors in Salah", "Sunnah of The Prophet"])
    if topic == "5 Common Errors in Salah":
        st.write("1. Rushing - Pray slowly, don't rush.")
        st.write("2. Not covering Awrah properly.")
        st.write("3. Looking around - Look at place of Sujood.")
        st.write("4. Not saying Takbeer properly - Say Allahu Akbar clearly.")
        st.write("5. Praying without Wudu - Always check your Wudu.")
    else:
        st.write("1. Smile - Sunnah is to smile.")
        st.write("2. Start with Bismillah.")
        st.write("3. Use Miswak before Salah.")
        st.write("4. Eat with right hand.")
        st.write("5. Sleep on right side.")
    st.write("Daily Dua: Bismillahi Tawakkaltu Alallah.")

else:
    st.header("Internet Guru")
    st.write("Today's Tip: Post 1 video every day. Consistency beats talent.")
