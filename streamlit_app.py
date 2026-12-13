import streamlit as st
import math

st.set_page_config(page_title="SMI ENTERPRISES", page_icon="🕌")
st.title("SMI ENTERPRISES")
st.write("By Suleiman, Barnawa, Kaduna")
lang = st.selectbox("Language", ["Hausa", "English", "Pidgin", "Yoruba", "Igbo"])

MENU = {
"Hausa": ["Littafin Aikina", "Likitancin Welding", "Kididdigar Shinge", "Zane na Najeriya", "Taswirar Barnawa", "Hadisi", "Koyon Larabci", "Malam Addini", "Internet Guru", "Wuraren SMI"],
"English": ["My Work Notebook", "Welding Doctor", "Fence Calculator", "Nigerian Designs", "Barnawa Map", "Hadith", "Arabic Course", "Deen Teacher", "Internet Guru", "SMI Places"],
"Pidgin": ["My Work Book", "Welding Doctor", "Fence Calculator", "Naija Designs", "Barnawa Map", "Hadith", "Arabic Course", "Deen Teacher", "Internet Guru", "SMI Places"],
"Yoruba": ["Iwe Ise Mi", "Dokita Welding", "Fence Calculator", "Apere Naijiria", "Maapu Barnawa", "Hadith", "Eko Larubawa", "Malamu Esin", "Internet Guru", "Ibi SMI"],
"Igbo": ["Akwukwo Oru M", "Dokita Welding", "Fence Calculator", "Nhazi Naijiria", "Map Barnawa", "Hadith", "Nkuzi Arabic", "Onye Nkuzi Okpukpe", "Internet Guru", "Ebe SMI"]
}
st.write("Welcome")
name = st.text_input("Your Name")
if name:
    st.write("Welcome " + name)
options = MENU[lang]
choice = st.selectbox("What do you want?", options)
idx = options.index(choice)

if idx == 0:
    st.header(options[0])
    if "jobs" not in st.session_state:
        st.session_state.jobs = []
    customer = st.text_input("Customer Name")
    phone = st.text_input("Customer Phone")
    job_type = st.selectbox("Work", ["Door", "Gate", "Fence", "Square Box", "Window"])
    voice = st.file_uploader("Voice Note", type=["mp3", "wav", "ogg", "m4a"])
    if voice:
        st.audio(voice)
    length = st.number_input("Length in Feet", min_value=1.0, value=7.0)
    width = st.number_input("Width in Feet", min_value=1.0, value=4.0)
    height = st.number_input("Height in Feet", min_value=1.0, value=5.0)
    view = st.selectbox("View", ["FRONT VIEW Only", "SIDE VIEW Only", "BOTH VIEWS"])
    if view == "FRONT VIEW Only":
        photo = st.file_uploader("Upload FRONT VIEW", type=["jpg", "png", "jpeg"], key="f")
        if photo:
            st.image(photo)
    elif view == "SIDE VIEW Only":
        photo = st.file_uploader("Upload SIDE VIEW", type=["jpg", "png", "jpeg"], key="s")
        if photo:
            st.image(photo)
    else:
        col1, col2 = st.columns(2)
        with col1:
            p1 = st.file_uploader("Upload FRONT", type=["jpg", "png", "jpeg"], key="f2")
            if p1:
                st.image(p1)
        with col2:
            p2 = st.file_uploader("Upload SIDE", type=["jpg", "png", "jpeg"], key="s2")
            if p2:
                st.image(p2)
    note = st.text_area("Note")
    if st.button("Save This Job"):
        if customer:
            st.session_state.jobs.append(customer)
            st.success("Saved")
    for j in st.session_state.jobs:
        st.write(j)

elif idx == 1:
    st.header(options[1])
    problem = st.selectbox("Problem", ["Door hinge loose", "Gate bending", "Joint cracked", "Rust"])
    photo = st.file_uploader("Upload Picture", type=["jpg", "png", "jpeg"])
    if photo:
        st.image(photo)
    if st.button("Diagnose"):
        st.write("Fix: Grind clean, weld slowly, 2 passes.")

elif idx == 2:
    st.header(options[2])
    length_ft = st.number_input("Length of Fence in Feet", min_value=10, value=100)
    poles = math.ceil(length_ft / 10) + 1
    st.write("Poles needed:")
    st.write(poles)
    st.write("Total Pipes:")
    st.write(poles + math.ceil(length_ft * 2 / 20))

elif idx == 3:
    st.header(options[3])
    d = st.selectbox("Design", ["Simple Gate", "Fence Design", "Window Protector", "Door Design"])
    if d == "Simple Gate":
        st.write("Black plus Gold, strong hinges, easy to open.")
    elif d == "Fence Design":
        st.write("1 inch pipe top, 1.5 inch pole, diamond in middle.")
    elif d == "Window Protector":
        st.write("Straight bars, small space, flower in middle.")
    else:
        st.write("Solid door, small design on top, 1.5 inch frame.")

elif idx == 4:
    st.header(options[4])
    area = st.selectbox("Barnawa Area", ["Barnawa Low Cost", "Barnawa New Extension", "Barnawa Market Area", "Barnawa GRA", "Barnawa High Cost"])
    st.write(area)
    st.write("Barnawa Modern Market - Open 7am to 7pm")
    st.write("Barnawa Central Mosque")
    st.write("Barnawa Low Cost Primary School")
    new_place = st.text_input("Add New Barnawa Place")
    if new_place:
        st.write("Saved: " + new_place)

elif idx == 5:
    st.header(options[5])
    st.write("Kutub Al-Sittah - 6 Books - English + Arabic + Vivid Explanation")
    book = st.selectbox("Choose Book", ["Sahih Al-Bukhari", "Sahih Muslim", "Sunan Abu Dawud", "Jami At-Tirmidhi", "Sunan An-Nasai", "Sunan Ibn Majah"])
    st.write("Book: " + book)
    st.write("---")
    st.subheader("1. Search By Hadith Number")
    hadith_number = st.text_input("Hadith Number")
    search_btn = st.button("Search Hadith")
    HADITH_DB = {
        "Sahih Al-Bukhari": {
            "1": ("Actions are by intentions, and every person will have only what they intended.", "INNAMA AL AMALU BINNIYYAT"),
            "2": ("Islam is built on five: Testimony, Prayer, Zakat, Hajj, Fasting.", "BUNIYA AL ISLAM ALA KHAMS"),
            "7": ("The best of you is the one who learns Quran and teaches it.", "KHAIRUKUM MAN TAALLAMA AL QURAN WA ALLAMAHU")
        },
        "Sahih Muslim": {
            "1": ("Actions are by intentions.", "INNAMA AL AMALU BINNIYYAT"),
            "10": ("None of you truly believes until he loves for his brother what he loves for himself.", "LA YUMINU AHADUKUM HATTA YUHIBBA LI AKHIHI"),
            "100": ("Purity is half of faith, and Alhamdulillah fills the scale.", "AT TUHURU SHATRUL IMAN")
        },
        "Sunan Abu Dawud": {
            "1": ("Actions are by intentions.", "INNAMA AL AMALU BINNIYYAT"),
            "2": ("Prayer is the pillar of religion.", "AS SALATU IMADUD DEEN")
        },
        "Jami At-Tirmidhi": {
            "1": ("The best of you is the one who learns Quran and teaches it.", "KHAIRUKUM MAN TAALLAMA AL QURAN")
        },
        "Sunan An-Nasai": {
            "1": ("Actions are by intentions.", "INNAMA AL AMALU BINNIYYAT")
        },
        "Sunan Ibn Majah": {
            "1": ("Seeking knowledge is obligatory on every Muslim.", "TALABUL ILMI FARIDATUN ALA KULLI MUSLIM")
        }
    }
    if search_btn:
        if hadith_number:
            found = HADITH_DB.get(book, {}).get(hadith_number.strip())
            if found:
                st.success("Found - " + book + " Hadith No " + hadith_number)
                st.write("Hadith: " + found[0])
                st.write("Arabic: " + found[1])
            else:
                st.write("Not yet in app. Tell me, I will add it.")
        else:
            st.write("Type a number first, example: 1")
    st.write("---")
    st.subheader("2. Ask a Question - Answer Like The Prophet")
    q = st.text_input("Your Hadith question")
    ask_btn = st.button("Ask - Get Answer")
    if ask_btn and q:
        qq = q.lower()
        if "parent" in qq or "mother" in qq or "father" in qq:
            answer = "The Prophet was asked: Who deserves my best company? He said: Your mother, then your mother, then your mother, then your father."
            source = "Sahih Al-Bukhari, Sahih Muslim"
            explain = "Mother suffered most, so she deserves most kindness. Father is next. Example: Your mother calls, stop welding, answer softly."
        elif "anger" in qq or "angry" in qq:
            answer = "A man said: Advise me. The Prophet said: Do not become angry. He repeated it: Do not become angry."
            source = "Sahih Al-Bukhari"
            explain = "Anger makes you say what you will regret. Strong person controls himself. Example: Customer argues price, do not shout, keep quiet."
        elif "best" in qq:
            answer = "The Prophet was asked: What is the best deed? He said: Prayer on its time, then kindness to parents, then striving in the way of Allah."
            source = "Sahih Al-Bukhari"
            explain = "Best deed is simple: Pray on time, be good to parents. Example: Leave welding at Zuhr, pray, then greet mother."
        elif "neighbour" in qq or "neighbor" in qq:
            answer = "The Prophet said: Jibril kept advising me about the neighbour until I thought he would make him an heir."
            source = "Sahih Al-Bukhari"
            explain = "Neighbour is almost like family. Do not harm him, share food. Example: In Barnawa, share food at Sallah, greet him."
        elif "money" in qq or "rich" in qq:
            answer = "The Prophet said: True richness is not having many things. True richness is richness of the soul."
            source = "Sahih Al-Bukhari"
            explain = "Rich is not big shop. Rich is content heart. Example: Small shop but happy and thankful is rich."
        elif "forgive" in qq or "sorry" in qq:
            answer = "The Prophet said: Be merciful to those on earth, and the One in heaven will be merciful to you."
            source = "Sunan Abu Dawud"
            explain = "If you forgive people, Allah will forgive you. Example: Friend owes you, says sorry, forgive him."
        elif "prayer" in qq or "salah" in qq:
            answer = "The Prophet said: Prayer is the pillar of religion."
            source = "Sunan Abu Dawud"
            explain = "Salah is pole holding Deen. If Salah is good, all deeds are good. Example: Tent falls without pole."
        elif "knowledge" in qq or "learn" in qq:
            answer = "The Prophet said: Seeking knowledge is obligatory on every Muslim."
            source = "Sunan Ibn Majah"
            explain = "Learning is duty for everyone. Example: You learn one Arabic letter, teach your sister."
        elif "intention" in qq or "niyyah" in qq:
            answer = "The Prophet said: Actions are by intentions, and every person will have only what they intended."
            source = "Sahih Al-Bukhari No 1"
            explain = "Allah rewards based on WHY you did it. Example: Two people give 500 Naira, one for show, one for Allah."
        elif "love" in qq or "brother" in qq or "sister" in qq:
            answer = "The Prophet said: None of you truly believes until he loves for his brother what he loves for himself."
            source = "Sahih Muslim No 10"
            explain = "Want good for others like you want for yourself. Example: You want good customer, want same for your brother welder."
        else:
            answer = "The Prophet said: The best of you is the one with the best character."
            source = "Sahih Al-Bukhari"
            explain = "Good character is summary of Islam. Be honest, kind, do not cheat. Example: Tell customer true price."
        st.success("Answer in the way of the Prophet")
        st.write("Hadith: " + answer)
        st.write("Source: " + source)
        st.write("Clear Explanation: " + explain)
    st.write("---")
    st.subheader("3. I Do Not Understand - Explain This Part Vividly")
    st.write("Type the confusing word here. Example: intention, pillar, heir, mercy, soul")
    confusing = st.text_input("Which part confuses you?")
    explain_btn = st.button("Explain This Part Vividly For Me")
    if explain_btn and confusing:
        cc = confusing.lower()
        st.write("You asked about: " + confusing)
        if "intention" in cc or "niyyah" in cc or "niyat" in cc:
            st.write("VIVID - Intention")
            st.write("Intention is like the ENGINE of a car. People see the car body, that is your action. People do not see the engine, that is your intention.")
            st.write("Example: You weld a gate. Body is gate. Engine is WHY. If engine is for Allah, to feed family halal, car goes to Jannah. If engine is to show off, car goes nowhere.")
            st.write("Today: Before work, say in heart: Ya Allah, I do this for You.")
        elif "pillar" in cc or "pole" in cc:
            st.write("VIVID - Pillar")
            st.write("Pillar is like iron pole holding your fence roof. If you remove pole, roof falls.")
            st.write("Salah is pillar of Deen. If you remove Salah, Deen falls. You can have money, shop, clothes, but if no Salah, Deen has no pillar.")
            st.write("Today: Do not let work remove your pillar. Stop work, pray, then go back.")
        elif "heir" in cc or "inherit" in cc or "neighbour" in cc or "neighbor" in cc:
            st.write("VIVID - Heir and Neighbour")
            st.write("Heir is the person who gets your property when you die. Like your son gets your shop.")
            st.write("Jibril told the Prophet so many times: Treat neighbour well, until the Prophet thought neighbour will get inheritance like son.")
            st.write("That is how important neighbour is. In Barnawa, neighbour is first to help when house catches fire.")
            st.write("Today: Greet your neighbour, ask: Are you fine?")
        elif "soul" in cc or "rich" in cc or "content" in cc:
            st.write("VIVID - Richness of Soul")
            st.write("Imagine two men. Man 1 has 3 shops, 2 cars, but never happy, always wants more, cannot sleep.")
            st.write("Man 2 has small welding shop, one room, but says Alhamdulillah every day, sleeps peacefully, smiles.")
            st.write("Who is rich? Man 2. Because his soul is rich. Richness of soul means heart is satisfied.")
            st.write("Today: Count 3 things Allah gave you, say Alhamdulillah.")
        elif "mercy" in cc or "merciful" in cc or "forgive" in cc:
            st.write("VIVID - Mercy")
            st.write("Mercy is like when mother catches you doing wrong, but instead of beating you, she hugs you and says: Do not do it again.")
            st.write("Allah is more merciful than mother. And He says: If you show mercy to people on earth, I will show mercy to you in heaven.")
            st.write("Example: Friend breaks your tool. You are angry. But you say: It is okay, I forgive you. Allah will forgive your big sins too.")
            st.write("Today: Forgive one person.")
        elif "anger" in cc or "angry" in cc:
            st.write("VIVID - Anger")
            st.write("Anger is like fire in your chest. When fire burns, it burns your tongue first. You say bad words, then fire cools, you regret.")
            st.write("The Prophet said: Do not get angry. He did not say never feel anger. He said do not let anger control you.")
            st.write("Like a driver: Car shakes, you hold steering well, you do not let car crash.")
            st.write("Today: When angry, keep quiet, sit down, drink water, make wudu.")
        elif "brother" in cc or "sister" in cc or "love" in cc:
            st.write("VIVID - Love For Your Brother")
            st.write("Imagine you have one sweet meat. You love it. You want to eat it alone.")
            st.write("Islam says: If you truly believe, you will want your brother to also get sweet meat like you. Not: I eat, he watches. But: I eat, he eats too.")
            st.write("Example: You get a big gate job. Your brother welder has no job. Instead of laughing, you say: Ya Allah, give him job too.")
            st.write("Today: Pray for one person to get good like you got.")
        elif "purity" in cc or "clean" in cc or "wudu" in cc:
            st.write("VIVID - Purity")
            st.write("Purity is cleanliness. Body, clothes, shop, heart. Imagine you want to meet a big man, a governor. You will bath, wear clean cloth.")
            st.write("When you meet Allah in Salah, you must be even cleaner. That is why wudu.")
            st.write("Half of faith is cleanliness. Today: Before Salah, make fresh wudu, wear clean cloth.")
        else:
            st.write("VIVID explanation for: " + confusing)
            st.write("Imagine this Hadith is like a gate. The confusing part is one hinge of the gate. If hinge is broken, gate will not open well.")
            st.write("Tell me in WhatsApp exactly which Hadith and which word confused you, I will explain it with a story from your welding shop.")
            st.write("Try one of these: intention, pillar, heir, soul, mercy, anger, brother, purity")
        st.write("Do you understand now? If not, type the word again in different way.")

elif idx == 6:
    st.header(options[6])
    st.write("From Alif To Quran - For Your Sisters Too")
    st.write("Lesson 1: Alif, Ba, Ta")
    st.write("ALIF")
    st.write("BA")
    st.write("TA")
    st.write("THA")
    st.write("JEEM")
    st.write("WALAD - A Boy")
    st.write("QITT - A Cat")
    st.write("BAAB - Door")
    st.write("KITAAB - Book")
    st.write("Lesson 2: How to join letters")
    st.write("Lesson 3: Short Surahs")

elif idx == 7:
    st.header(options[7])
    st.write("Deen Teacher - For You And Your Sisters")
    st.write("1. Salah - 5 Daily Prayers")
    st.write("2. Night Dhikr - Before Sleep")
    st.write("3. Suratul Mulk - Read Every Night")
    st.write("4. Fasting - Monday and Thursday")
    st.write("5. Good Character - Respect Parents")
    dhikr = st.selectbox("Dhikr", ["SubhanAllah 33", "Alhamdulillah 33", "Allahu Akbar 33", "Astaghfirullah", "Ayatul Kursi"])
    st.write("You chose: " + dhikr)

elif idx == 8:
    st.header(options[8])
    st.write("Internet Guru - How To Make Money Online")
    st.write("1. Sell your welding on WhatsApp and Facebook")
    st.write("2. Show your designs, people will call you")
    st.write("3. Learn free skills: CapCut, Canva")
    st.write("4. Never pay for fake money doubling")

else:
    st.header(options[9])
    st.write("SMI Places - Barnawa And Kaduna")
    st.write("Add your welding shop here.")
    place = st.text_input("Name of Place")
    if place:
        st.write("Saved: " + place)
