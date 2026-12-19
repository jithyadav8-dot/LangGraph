# chatbot/streamlit_frontend.py
import streamlit as st
from langchain_core.messages import HumanMessage
from langgraph_backend import chatbot

CONFIG = {"configurable": {"thread_id": "thread-1"}}

if "message_history" not in st.session_state:
    st.session_state["message_history"] = []

# Render conversation history on every rerun
for message in st.session_state["message_history"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Type your message here")

if user_input:
    st.session_state["message_history"].append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # response = chatbot.invoke(
    #     {"msg": [HumanMessage(content=user_input)]},
    #     config=CONFIG,
    # )
    # ai_message = response["msg"][-1].content

    # 
    with st.chat_message("assistant"):
       ai_message = st.write_stream(
           message_chunk.content for message_chunk,metadata in chatbot.stream(
                {'msg': [HumanMessage(content = user_input)]},
                config = {"configurable": {"thread_id": "thread-1"}},
                stream_mode = 'messages'     )
        )
    st.session_state["message_history"].append({"role": "assistant", "content": ai_message})