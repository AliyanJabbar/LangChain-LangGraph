from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="gemma3:1b",
    base_url="http://localhost:11434",
)

response = llm.invoke("Hello!")

print(response)