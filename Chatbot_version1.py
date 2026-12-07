from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

Model = ChatOllama(
    model="qwen2.5:1.5b"
)

Chat_History = [
    SystemMessage(content="You are a helpful assistant.")
]

while True:
    user_input = input("User: ")
    Chat_History.append(HumanMessage(content= user_input))
    if user_input.lower() == 'exit':
        break
    response = Model.invoke(Chat_History)
    Chat_History.append(AIMessage(content=response.content))
    print("AI: ", response.content)
print("Happy to assist you, See you soon.")
