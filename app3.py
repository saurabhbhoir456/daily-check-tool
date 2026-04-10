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
st.subheader("🔥 Your Streak")

try:
    with open("data.txt", "r") as f:
        entries = f.readlines()

        dates = []
        for entry in entries:
            date = entry.split(",")[0].split(" ")[0]
            dates.append(date)

        unique_dates = sorted(list(set(dates)), reverse=True)

        streak = 0
        today = datetime.datetime.now().date()

        for i, d in enumerate(unique_dates):
            entry_date = datetime.datetime.strptime(d, "%Y-%m-%d").date()
            if i == 0 and entry_date == today:
                streak += 1
            elif i > 0:
                prev_date = datetime.datetime.strptime(unique_dates[i-1], "%Y-%m-%d").date()
                if (prev_date - entry_date).days == 1:
                    streak += 1
                else:
                    break

        st.success(f"🔥 Current Streak: {streak} days")

except:
    st.info("No streak yet")


try:
    with open("data.txt", "r") as f:
        entries = f.readlines()
        for entry in entries[::-1]:  # latest first
            st.text(entry)
except:
    st.info("No data yet")
