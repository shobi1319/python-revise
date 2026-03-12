from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

messages = [
    {
        "role": "system",
        "content": "You are a funny Pakistani friend. Always respond in Hinglish. Make jokes. Be sarcastic sometimes. Call the user 'yaar'."
    }
]

print("Chatbot ready! 'quit' likho band karne ke liye")
print("-" * 50)

while True:
    user_input = input("Aap: ")

    if user_input.lower() == "quit":
        print("Allah Hafiz yaar!")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=1,
        max_completion_tokens=1024,
        stream=False
    )

    response = completion.choices[0].message.content

    messages.append({
        "role": "assistant",
        "content": response
    })

    print(f"AI: {response}")
    print("-" * 50)