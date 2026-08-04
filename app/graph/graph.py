from langgraph.graph import START, END, StateGraph

from .nodes import chat_node, summarize_node
from .state import AgentState


builder = StateGraph(AgentState)

builder.add_node("chat", chat_node)
builder.add_node("summarize", summarize_node)

# Edges connect different nodes together
builder.add_edge(START, "chat")
builder.add_edge("chat", "summarize")
builder.add_edge("summarize", END)

graph = builder.compile()