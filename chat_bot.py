import os
import dotenv
from openai import OpenAI
import tiktoken
from transformers import AutoTokenizer

dotenv.load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise RuntimeError("GROQ_API_KEY is not set. Add it to a .env file.")


class ChatBot:
    def __init__(self):
        self.llm = OpenAI(api_key=groq_api_key, base_url="https://api.groq.com/openai/v1")
        self.messages = [
            {
                "role": "system",
                "content": "You are a helpful assistant that greets the user and answers questions to the best of your ability."
            }
        ]

        self.total_tokens_used = 0

    def bot(self, user_input):
        self.messages.append({"role": "user", "content": user_input})
        api_response = self.llm.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=self.messages
        )

        response_text = api_response.choices[0].message.content
        self.messages.append({"role": "assistant", "content": response_text})
        if api_response.usage:
            self.total_tokens_used += api_response.usage.total_tokens
        return response_text

    def chat(self):
        encoding = AutoTokenizer.from_pretrained("EleutherAI/gpt-neo-2.7B")
        while True:
            user_input = input("Ask me anything: ").strip()
            
            if user_input.lower() in ["exit", "quit"]:
                print("Goodbye!")
                break

            token_count = len(encoding.encode(user_input))
            print(f"Token count for input: {token_count}")
            if len(encoding.encode(user_input)) > 10:
                print("Input exceeds 10 tokens. Please enter a shorter message.")
                continue

            if self.total_tokens_used >= 300:
                print("Token limit reached. Ending chat.")
                break

            bot_response = self.bot(user_input)
            print(bot_response)

    def report(self):
        for message in self.messages:
            role = message["role"]
            content = message["content"]
            print(f"{role.capitalize()}: {content}")
        print(f"Total tokens used: {self.total_tokens_used}")

def main():

    ChatBot_instance = ChatBot()
    ChatBot_instance.chat()
    ChatBot_instance.report()
    # print(f"Total tokens used: {ChatBot_instance.total_tokens_used}")

if __name__ == "__main__":
    main()