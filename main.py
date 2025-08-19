import streamlit as st
from langchain.schema import HumanMessage, SystemMessage
from chatbot import run_query   # ✅ import chatbot logic

st.set_page_config(page_title="⚾ MLB Prediction Copilot", layout="wide")

if "messages" not in st.session_state:
    st.session_state["messages"] = [
        SystemMessage(content="You are a helpful assistant that predicts baseball stats and explains them.")
    ]

st.markdown("<h1 style='text-align: center;'>⚾ MLB Prediction Copilot</h1>", unsafe_allow_html=True)

# Display history
for msg in st.session_state["messages"]:
    if isinstance(msg, HumanMessage):
        st.markdown(f"**You:** {msg.content}")
    else:
        st.markdown(f"**Copilot:** {msg.content}")

# Input
user_prompt = st.text_input("Ask me for a prediction...")

if st.button("Send") and user_prompt:
    st.session_state["messages"].append(HumanMessage(content=user_prompt))

    # Call the chatbot
    result = run_query(user_prompt)

    st.session_state["messages"].append(SystemMessage(content=result))
    st.rerun()
