# chatbot/langgraph_backend.py
from typing import TypedDict, Annotated
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
import sqlite3

load_dotenv(override=True)
llm = ChatOpenAI(model="gpt-4o-mini")

class chatState(TypedDict):
    msg: Annotated[list[BaseMessage], add_messages]

def chat_node(state: chatState):
    response = llm.invoke(state["msg"])
    return {"msg": [response]}


conn = sqlite3.connect(database='chatbot.db', check_same_thread=False)
checkpointer = SqliteSaver(conn = conn)


graph = StateGraph(chatState)
graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

chatbot = graph.compile(checkpointer=checkpointer)

checkpointer.list(None)

def retrieve_all_threads():
    all_threads = set()
    for checkpoint in checkpointer.list(None):
        all_threads. add(checkpoint.config['configurable'][ 'thread_id'])

    return list(all_threads)