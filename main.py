import streamlit as st
from helper import get_response

st.set_page_config(page_title="Student Help Desk Chatbot")

st.title("🎓 STUDENT HELP DESK CHATBOT")

# 🔹 Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# 🔹 Display chat messages
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(
            f"<div style='text-align:right; background-color:#2b6cb0; color:white; padding:10px; border-radius:10px; margin:5px'>{msg['content']}</div>",
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"<div style='text-align:left; background-color:#2d3748; color:white; padding:10px; border-radius:10px; margin:5px'>{msg['content']}</div>",
            unsafe_allow_html=True
        )

# 🔹 Input box
user_input = st.text_input("Type a message...", key="input")

# 🔹 Buttons row (quick suggestions like your UI)
cols = st.columns(6)
buttons = ["Hello!", "Timetable", "Exam", "Assignment", "Help", "Bye"]

for i, btn in enumerate(buttons):
    if cols[i].button(btn):
        user_input = btn

# 🔹 Send message
if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Get bot response
    response = get_response(user_input)

    # Add bot response
    st.session_state.messages.append({"role": "bot", "content": response})

    st.rerun()