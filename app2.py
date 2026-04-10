import streamlit as st
import datetime

st.title("🧠 Daily Check Tool")

name = st.text_input("Enter your name")
mood = st.text_input("How are you feeling today?")
task = st.text_input("What is ONE small thing you will do today?")
done = st.selectbox("Did you complete it?", ["Select", "yes", "no"])

if st.button("Save Entry"):
    if name and mood and task and done != "Select":
        date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

        data = f"{date}, {name}, {mood}, {task}, {done}\n"

        with open("data.txt", "a") as f:
            f.write(data)

        st.success("✅ Entry Saved!")
    else:
        st.warning("⚠️ Please fill all fields")

# Show saved data
st.subheader("📊 Past Entries")


try:
    with open("data.txt", "r") as f:
        entries = f.readlines()
        for entry in entries[::-1]:  # latest first
            st.text(entry)
except:
    st.info("No data yet")