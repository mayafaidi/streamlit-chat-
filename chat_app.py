import streamlit as st
import random
import time

col1, col2 = st.columns([6,1])

with col1:
    st.title(" Maya Chat")

with col2:
    if st.button("clear"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

def generate_response(user_input):
    user_input = user_input.lower()

    greetings = ["hi", "hello", "hey"]

    if any(word in user_input for word in greetings):
        return random.choice([
            "Hi ",
            "Hello there",
            "Hey How can I help you?"
        ])
    elif "name" in user_input:
        return "I'm Maya Chat "
    elif "how are you" in user_input:
        return random.choice([
            "I'm doing great!",
            "All good here ",
            "Feeling awesome!"
        ])
    elif "bye" in user_input:
        return "Goodbye! "
    elif "help" in user_input:
        return "You can say hello, ask my name, or ask how I am!"
    elif "who made you" in user_input:
        return "I was created by Maya "
    elif "what can you do" in user_input:
        return "I can chat with you using simple rule-based responses!"
    else:
        return "Hmm... I’m not sure about that "

user_input = st.chat_input("Type your message here...")

if user_input and user_input.strip() != "":
    
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    response = generate_response(user_input)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        for word in response.split():
            full_response += word + " "
            message_placeholder.markdown(full_response)
            time.sleep(0.05)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })