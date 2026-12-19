# chatbot/streamlit_frontend.py
import streamlit as st
from langchain_core.messages import HumanMessage
from langgraph_backend import chatbot
import uuid

#Utility functions
def generate_thread_id():
    thread_id = uuid.uuid4()
    return thread_id

def reset_chat():
    thread_id = generate_thread_id()
    st.session_state['thread_id']=thread_id 
    add_thread(st.session_state['thread_id'])
    st.session_state['message_history'] = []
def add_thread(thread_id):
    if thread_id not in st.session_state['chat_threads']:
        st.session_state['chat_threads'].append(thread_id)
def load_convo(thread_id):
    state = chatbot.get_state(config={"configurable": {"thread_id": thread_id}})
    return state.values.get("msg", [])
#session setup
if "message_history" not in st.session_state:
    st.session_state["message_history"] = []
if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()
if 'chat_threads' not in st.session_state:
    st.session_state['chat_threads'] = []
add_thread(st.session_state['thread_id'])
CONFIG = {"configurable": {"thread_id": st.session_state['thread_id']}}


#sidebar ui
st.sidebar.title('LangGraph Chatbot')

if st.sidebar.button('New Chat'):
    reset_chat()

st.sidebar.header('My Conversations')
for thread_id in st.session_state['chat_threads']:
    if st.sidebar.button(str(thread_id)):
        st.session_state['thread_id'] = thread_id
        messages =  load_convo(thread_id)
        temp_msgs = []
        for i in messages:
            if isinstance(i, HumanMessage):
                role='user'
            else:
                role='assistant'
            temp_msgs. append ({'role' : role, 'content': i.content})
        st.session_state['message_history'] = temp_msgs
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
                config = CONFIG,
                stream_mode = 'messages' )
        )
    st.session_state["message_history"].append({"role": "assistant", "content": ai_message})