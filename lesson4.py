from groq import Groq
import os

class Chatbot:
    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        self.history = []

    def save_history(self, role, message):
        with open("history.txt", "a") as file:
            file.write(f"{role}: {message}\n")

    def chat(self, user_input):
        self.history.append({"role": "user", "content": user_input})

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=self.history
        )

        reply = response.choices[0].message.content
        self.history.append({"role": "assistant", "content": reply})

        self.save_history("You", user_input)
        self.save_history("Bot", reply)

        return reply

    def run(self):
        print("Chatbot ready! Type 'quit' to exit")
        while True:
            user_input = input("You: ")
            if user_input.lower() == "quit":
                print("Bye!")
                break
            try:
                response = self.chat(user_input)
                print(f"Bot: {response}")
            except Exception as e:
                print(f"Error: {e}")

bot = Chatbot()
bot.run()