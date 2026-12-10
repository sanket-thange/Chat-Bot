import os
import dotenv
from openai import OpenAI

dotenv.load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise RuntimeError("GROQ_API_KEY is not set. Add it to a .env file.")

llm = OpenAI(api_key=groq_api_key, base_url="https://api.groq.com/openai/v1")


messages = []


def bot(user_input):

    messages.append({"role": "user", "content": user_input})
    response = llm.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages
    )


    response = response.choices[0].message.content
    messages.append({"role": "assistant", "content": response})
    return response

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

if __name__ == "__main__":
    main()