import streamlit as st
import os
import json
import pandas as pd
import matplotlib.pyplot as plt

# Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Title
st.title("AI Gym Fitness Assistant")

# Sidebar Menu
menu = st.sidebar.selectbox(
    "Choose Feature",
    [
        "Home",
        "BMI Calculator",
        "Workout Analytics",
        "Goal Tracker",
        "Chatbot"
    ]
)

# ---------------- HOME ---------------- #

if menu == "Home":

    st.header("Start Workout")

    # Exercise Selection
    exercise = st.selectbox(
        "Choose Exercise",
        ["Squat", "Pushup"]
    )

    # Start Exercise
    if st.button("Start Exercise"):

        if exercise == "Squat":

            os.system(
                'python ../backend/modules/workout_detection/squat.py'
            )

        elif exercise == "Pushup":

            os.system(
                'python ../backend/modules/workout_detection/pushup.py'
            )

    # Workout History
    st.header("Workout History")

    try:

        with open(
            "../backend/modules/workout_detection/workout_history.json",
            "r"
        ) as file:

            data = json.load(file)

        df = pd.DataFrame(data)

        st.dataframe(df)

    except:

        df = pd.DataFrame()

        st.warning("No workout history found")

    # Motivation
    st.header("Daily Motivation")

    st.write(
        "💪 Stay consistent. Small progress is still progress."
    )

# ---------------- BMI ---------------- #

elif menu == "BMI Calculator":

    st.header("BMI Calculator")

    weight = st.number_input(
        "Enter Weight (kg)",
        min_value=1.0
    )

    height = st.number_input(
        "Enter Height (m)",
        min_value=0.5
    )

    if st.button("Calculate BMI"):

        bmi = weight / (height ** 2)

        st.success(f"Your BMI is: {bmi:.2f}")

        if bmi < 18.5:

            st.info(
                "Diet Suggestion: High Protein Diet"
            )

        elif bmi < 25:

            st.info(
                "Diet Suggestion: Balanced Diet"
            )

        else:

            st.warning(
                "Diet Suggestion: Low Calorie Diet"
            )

# ---------------- ANALYTICS ---------------- #

elif menu == "Workout Analytics":

    st.header("Workout Analytics")

    try:

        with open(
            "../backend/modules/workout_detection/workout_history.json",
            "r"
        ) as file:

            data = json.load(file)

        df = pd.DataFrame(data)

    except:

        df = pd.DataFrame()

    if not df.empty:

        total_workouts = len(df)

        total_reps = df["reps"].sum()

        total_calories = df["calories"].sum()

        st.write("Total Workouts:", total_workouts)

        st.write("Total Reps:", total_reps)

        st.write(
            "Total Calories Burned:",
            total_calories
        )

        performance_score = (
            total_reps * 0.4
            + total_workouts * 10 * 0.3
            + total_calories * 0.3
        )

        st.success(
            f"Performance Score: {performance_score:.2f}"
        )

        # Progress Chart
        st.header("Workout Progress Chart")

        fig, ax = plt.subplots()

        ax.plot(df["reps"])

        ax.set_xlabel("Workout Session")

        ax.set_ylabel("Reps")

        ax.set_title("Workout Progress")

        st.pyplot(fig)

        # Daily Goal Tracker
        st.header("Daily Goal Tracker")

        goal = st.number_input(
            "Set Daily Rep Goal",
            min_value=1,
            value=20
        )

        completed_reps = df["reps"].sum()

        progress = min(
            completed_reps / goal,
            1.0
        )

        st.progress(progress)

        st.write(
            f"Completed {completed_reps} / {goal} reps"
        )

        if completed_reps >= goal:

            st.success(
                "Daily Goal Achieved! 🎉"
            )

        else:

            remaining = goal - completed_reps

            st.warning(
                f"{remaining} reps remaining"
            )

        # Weekly Progress Analytics
        st.header("Weekly Progress Analytics")

        # Reps Chart
        st.subheader("Reps Progress")

        fig1, ax1 = plt.subplots()

        ax1.plot(df["reps"])

        ax1.set_xlabel("Workout Session")

        ax1.set_ylabel("Reps")

        ax1.set_title("Reps Trend")

        st.pyplot(fig1)

        # Calories Chart
        st.subheader("Calories Burned")

        fig2, ax2 = plt.subplots()

        ax2.plot(df["calories"])

        ax2.set_xlabel("Workout Session")

        ax2.set_ylabel("Calories")

        ax2.set_title("Calories Trend")

        st.pyplot(fig2)

    else:

        st.warning("No workout history found")

# ---------------- GOAL TRACKER ---------------- #

elif menu == "Goal Tracker":

    st.header("Goal Tracker")

    st.write(
        "Track your daily workout consistency."
    )

# ---------------- CHATBOT ---------------- #

elif menu == "Chatbot":

    st.header("AI Gym Buddy")

    user_message = st.text_input(
        "Ask your Gym Buddy"
    )

    if st.button("Send"):

        response = ""

        if "tired" in user_message.lower():

            response = (
                "Take light exercise and stay hydrated."
            )

        elif "muscle" in user_message.lower():

            response = (
                "Focus on protein-rich foods and strength training."
            )

        elif "lazy" in user_message.lower():

            response = (
                "Consistency is more important than perfection."
            )

        else:

            response = (
                "Keep going! You're doing great."
            )

        st.session_state.messages.append(
            ("You", user_message)
        )

        st.session_state.messages.append(
            ("Gym Buddy", response)
        )

    for sender, message in st.session_state.messages:

        st.write(f"**{sender}:** {message}")