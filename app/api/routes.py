from fastapi import APIRouter
from langchain_core.messages import HumanMessage

from app.graph.graph import graph

router = APIRouter()

@router.get("/chat")
def chat(query: str):
    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=query)
            ],
            "summary": "",
        }
    )

    return {
        "response": result["messages"][-1].content,
        "summary": result["summary"],
    }