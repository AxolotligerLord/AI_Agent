import os
import json
from prompts import system_prompt
from call_functions import available_functions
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
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]


response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
    tools=available_functions,
)

message = response.choices[0].message

if message.tool_calls not in [None,""]:
    for tool_call in message.tool_calls:
        function_args = json.loads(tool_call.function.arguments or "{}")
        print(f"Calling function: {tool_call.function.name}({function_args})")
else:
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
