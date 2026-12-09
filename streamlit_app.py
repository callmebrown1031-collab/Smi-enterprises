import streamlit as st
st.title("SMI ENTERPRISES - SMI AI")
st.write("Deen + Quran Teacher + Internet Guru")
st.write("By Suleiman, For The Ummah")
name = st.text_input("Assalamu Alaikum, what is your name?")
st.write("Welcome,", name)
choice = st.selectbox("What do you want today?", ["Choose...", "Reminder about Allah", "Prophet Muhammad (SAW)", "Check Myself", "INTERNET GURU", "QURAN TEACHER"])
if choice == "Reminder about Allah":
    st.write("Allah says: He sent down tranquility into the hearts of the believers.")
    st.write(name, ", if your heart is heavy, go and pray.")
if choice == "Prophet Muhammad (SAW)":
    st.write("Prophet Muhammad (SAW) was called Al-Amin, the Trustworthy.")
    st.write("The best of you are those who learn the Quran and teach it.")
if choice == "Check Myself":
    fajr = st.radio("Did you pray Fajr today?", ["Yes", "No"])
    st.write("Alhamdulillah! Keep going." if fajr == "Yes" else "Wake up! Fajr is your victory.")
    quran = st.radio("Did you read Quran today?", ["Yes", "No"])
    st.write("Masha Allah!" if quran == "Yes" else "Go and learn just 4 letters now.")
if choice == "INTERNET GURU":
    topic = st.text_input("What is your video about?")
    st.write("Your VIRAL PLAN for:", topic)
    st.write("HOOK: Stop! If you dont know this about " + topic + ", you are missing out!")
    st.write("CAPTION: I learned this about " + topic + " and it changed me. #SMIEnterprises")
    st.write("HASHTAGS: #SMIEnterprises #Nigeria #FYP #IslamicReminder")
    st.write("SECRET: Post at 7pm Kaduna time. Reply to EVERY comment in 1 hour.")
if choice == "QURAN TEACHER":
    st.write("QURAN TEACHER - DAY 1")
    st.write("1. ALIF - Aaaah - Like A in Allah")
    st.write("2. BAA - Baa - Like B in Barnawa")
    st.write("3. TAA - Taa - Like T in Tea")
    st.write("4. THAA - Thaa - Tongue between teeth, like Th in Think")
    st.write("Practice 3 times: Alif, Baa, Taa, Thaa")
