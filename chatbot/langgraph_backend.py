# chatbot/langgraph_backend.py
from typing import TypedDict, Annotated
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

load_dotenv(override=True)
llm = ChatOpenAI(model="gpt-4o-mini")

class chatState(TypedDict):
    msg: Annotated[list[BaseMessage], add_messages]

def chat_node(state: chatState):
    response = llm.invoke(state["msg"])
    return {"msg": [response]}

checkpointer = MemorySaver()
graph = StateGraph(chatState)
graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

chatbot = graph.compile(checkpointer=checkpointer)
