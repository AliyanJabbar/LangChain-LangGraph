from langchain_ollama import ChatOllama
from langgraph.prebuilt import create_react_agent

llm = ChatOllama(
    model="gemma3:1b",
    temperature=0,
    base_url="http://localhost:11434", 
    num_predict=512 # approx 350 - 400 max words output
)

agent = create_react_agent(
    model=llm,
    tools=[],
)