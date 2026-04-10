import streamlit as st

st.title("🧠 Daily Check Tool")

name = st.text_input("Enter your name")
mood = st.text_input("How are you feeling today?")

if name and mood:
    st.write(f"Hello {name}")
    st.write(f"Mood: {mood}")

task = st.text_input("What is ONE small thing you will do today?")

if task:
    st.success(f"Do this for just 10 minutes: {task}")

done = st.selectbox("Did you complete it?", ["Select", "yes", "no"])

if done == "yes":
    st.success("🔥 Good job. You showed up.")
elif done == "no":
    st.warning("👍 It's okay. Try again tomorrow.")