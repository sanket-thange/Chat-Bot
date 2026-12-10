import os
import dotenv
from openai import OpenAI

dotenv.load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise RuntimeError("GROQ_API_KEY is not set. Add it to a .env file.")

llm = OpenAI(api_key=groq_api_key, base_url="https://api.groq.com/openai/v1")



def bot(user_input):

    response = llm.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": user_input}
        ]
    )

    return response.choices[0].message.content


def main():

    user_input = input("Ask me anything: ")
    bot_response = bot(user_input)
    print(bot_response)

if __name__ == "__main__":
    main()