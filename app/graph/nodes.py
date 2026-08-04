# A node is one step. 
# Example: 
# Search Website

# Another node
# Summarize

from .agent import llm, agent
from .state import AgentState

def chat_node(state: AgentState) -> AgentState:
    print(state)

    result = agent.invoke(state)

    return {
        "messages": result["messages"]
    }


def summarize_node(state: AgentState) -> AgentState:
    prompt = f"""
    Summarize the following conversation in 2-3 sentences.

    Conversation:
    {state["messages"]}
    """

    response = llm.invoke(prompt)

    return {
        "summary": response.content
    }