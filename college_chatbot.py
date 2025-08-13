# BotBusters
# Chatbot code
import streamlit as st
import openai

# Set your API key
openai.api_key = "YOUR_OPENAI_API_KEY"

st.set_page_config(page_title="College Chatbot", page_icon="🎓")
st.title("🎓 College Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
if prompt := st.chat_input("Ask me anything about college life..."):
    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate bot reply
    with st.chat_message("assistant"):
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=st.session_state.messages
        )
        reply = response.choices[0].message["content"]
        st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
