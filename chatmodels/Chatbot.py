from dotenv import load_dotenv
import os
import streamlit as st

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

load_dotenv()

gemini = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0
)

st.set_page_config(page_title="Funny AI Agent", page_icon="🤖")

st.title("🤖 Funny AI Agent")
st.write("Welcome! Type your message below.")

# same logic: message list with system message
if "message" not in st.session_state:
    st.session_state.message = [
        SystemMessage(content="You are a funny AI agent")
    ]

# show chat history
for msg in st.session_state.message:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)

    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

prompt = st.chat_input("you : ")

if prompt:
    if prompt == "0":
        st.warning("Chat ended.")
        st.stop()

    st.session_state.message.append(HumanMessage(content=prompt))

    with st.chat_message("user"):
        st.write(prompt)

    response = gemini.invoke(st.session_state.message)

    st.session_state.message.append(AIMessage(content=response.content))

    with st.chat_message("assistant"):
        st.write(response.content)