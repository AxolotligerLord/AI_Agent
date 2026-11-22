import os
from openai import OpenAI
from dotenv import load_dotenv
import argparse

load_dotenv()

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()


api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key is None:
    raise RuntimeError("Key not found or invalid")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

messages = [
    {"role": "user", "content": args.user_prompt},
]

response = client.chat.completions.create(
    model="openrouter/free",

    messages=messages,
)


if response.usage is None:
    raise RuntimeError("failed API request")
if args.verbose == True:
    print(
        "User prompt:", args.user_prompt,"\n",
        "Prompt tokens:", response.usage.prompt_tokens,"\n",
        "Response tokens:", response.usage.completion_tokens,"\n",
    "Response:","\n",
    response.choices[0].message.content
    )
else:
    print(
    "Response:","\n",
    response.choices[0].message.content
    )
