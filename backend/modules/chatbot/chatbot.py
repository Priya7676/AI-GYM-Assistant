print("AI Gym Buddy Started!")
print("Type 'exit' to stop.\n")

while True:

    user = input("You: ")

    if user.lower() == "exit":
        print("Goodbye!")
        break

    if "tired" in user.lower():
        print("Gym Buddy: Take light exercise and stay hydrated.\n")

    elif "muscle" in user.lower():
        print("Gym Buddy: Focus on protein-rich foods and strength training.\n")

    elif "lazy" in user.lower():
        print("Gym Buddy: Consistency is more important than perfection.\n")

    else:
        print("Gym Buddy: Keep going! You're doing great.\n")
st.header("AI Gym Buddy")

user_message = st.text_input("Ask your Gym Buddy")

if st.button("Send"):

    response = ""

    if "tired" in user_message.lower():
        response = "Take light exercise and stay hydrated."

    elif "muscle" in user_message.lower():
        response = "Focus on protein-rich foods and strength training."

    elif "lazy" in user_message.lower():
        response = "Consistency is more important than perfection."

    else:
        response = "Keep going! You're doing great."

    st.session_state.messages.append(
        ("You", user_message)
    )

    st.session_state.messages.append(
        ("Gym Buddy", response)
    )


for sender, message in st.session_state.messages:

    st.write(f"**{sender}:** {message}")