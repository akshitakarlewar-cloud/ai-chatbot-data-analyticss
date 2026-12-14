import streamlit as st
import uuid

from chatbot import Chatbot
import database
from analytics import show_analytics


# ---------------------------------
# Page Configuration
# ---------------------------------

st.set_page_config(
    page_title="AI Data Analytics Chatbot",
    page_icon="🤖",
    layout="wide"
)


# ---------------------------------
# Database Initialize
# ---------------------------------

database.init_db()


# ---------------------------------
# Chatbot Initialize
# ---------------------------------

if "bot" not in st.session_state:
    st.session_state.bot = Chatbot()


# ---------------------------------
# Session ID
# ---------------------------------

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())


# ---------------------------------
# Chat Messages Initialize
# ---------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------------------------
# Sidebar Navigation
# ---------------------------------

st.sidebar.title("🤖 AI Chatbot")

page = st.sidebar.radio(
    "Select Menu",
    ["Chatbot", "Analytics Dashboard"]
)


# ---------------------------------
# Chatbot Page
# ---------------------------------

if page == "Chatbot":

    # Website Heading

    st.title("🤖 AI Chatbot with Data Analytics")

    st.write(
        "Welcome! Ask me anything about Python, AI, SQL and Data Analytics."
    )

    st.divider()


    # Display Previous Messages

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.write(message["content"])


    # Chat Input

    user_question = st.chat_input(
        "Type your question here..."
    )


    if user_question:

        # Show User Message

        st.session_state.messages.append({
            "role": "user",
            "content": user_question
        })


        # Save User Message in Database

        database.save_message(
            st.session_state.session_id,
            "user",
            user_question
        )


        # Get Chatbot Response

        answer, confidence, matched_question = (
            st.session_state.bot.get_response(user_question)
        )


        # Save Assistant Message

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })


        # Save Assistant Response in Database

        database.save_message(
            st.session_state.session_id,
            "assistant",
            answer,
            confidence,
            matched_question
        )


        # Refresh Application

        st.rerun()


# ---------------------------------
# Analytics Dashboard Page
# ---------------------------------

elif page == "Analytics Dashboard":

    show_analytics()