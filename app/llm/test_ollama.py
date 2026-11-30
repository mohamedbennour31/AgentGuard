from langchain_ollama import ChatOllama

model = ChatOllama(
    model="llama3.1",
    temperature=0
)

response = model.invoke(
    "Explain least privilege in one sentence."
)

print("=== AgentGuard LLM Test ===")
print(response.content)
