import os
import dotenv
from openai import OpenAI

dotenv.load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise RuntimeError("GROQ_API_KEY is not set. Add it to a .env file.")

llm = OpenAI(api_key=groq_api_key, base_url="https://api.groq.com/openai/v1")


messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant that greets the user and answers questions to the best of your ability."
    }
]

total_tokens_used = 0

def bot(user_input):
    global total_tokens_used
    messages.append({"role": "user", "content": user_input})
    api_response = llm.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages
    )

    response_text = api_response.choices[0].message.content
    messages.append({"role": "assistant", "content": response_text})
    if api_response.usage:
        total_tokens_used += api_response.usage.total_tokens
    return response_text

def chat():
    while True:
        user_input = input("Ask me anything: ").strip().lower()
        if user_input in ["exit", "quit"]:
            print("Goodbye!")
            break
        bot_response = bot(user_input)
        print(bot_response)

def main():

    chat()
    print(f"Total tokens used: {total_tokens_used}")

if __name__ == "__main__":
    main()