from config import get_model

model = get_model()

chat = model.start_chat(history=[])

print("AI Chatbot Started!")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = chat.send_message(user_input)

    print("Bot:", response.text)
    print()