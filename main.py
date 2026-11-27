import argparse
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

from call_functions import available_functions, call_function
from prompts import system_prompt, verbose_system_prompt


def main():
    try:
        load_dotenv()

        parser = argparse.ArgumentParser(description="Chatbot")
        parser.add_argument("user_prompt", type=str, help="User prompt")
        parser.add_argument(
            "--verbose", action="store_true", help="Enable verbose output"
        )
        parser.add_argument(
            "--debug",
            action="store_true",
            help="gives information about model type, response status and system prompt.",
        )
        args = parser.parse_args()

        api_key = os.environ.get("OPENROUTER_API_KEY")
        if api_key is None:
            raise RuntimeError("Key not found or invalid")

        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
        )
        chosen_prompt = verbose_system_prompt if args.verbose else system_prompt
        messages = [
            {"role": "system", "content": chosen_prompt},
            {"role": "user", "content": args.user_prompt},
        ]
        for i in range(20):
            response = client.chat.completions.create(
                model="openrouter/free",
                messages=messages,
                tools=available_functions,
            )
            message = response.choices[0].message
            messages.append(message)

            if message.tool_calls:
                for tool_call in message.tool_calls:
                    result_message = call_function(tool_call)
                    messages.append(result_message)
                    if not result_message["content"]:
                        raise ValueError("content is empty")
            else:
                if response.usage is None:
                    raise RuntimeError("failed API request")
                if args.verbose:
                    print(
                        "User prompt:",
                        args.user_prompt,
                        "\n",
                        "Prompt tokens:",
                        response.usage.prompt_tokens,
                        "\n",
                        "Response tokens:",
                        response.usage.completion_tokens,
                        "\n",
                        "Response:",
                        "\n",
                        response.choices[0].message.content,
                    )
                else:
                    print("Response:", "\n", response.choices[0].message.content)
                if args.debug:
                    print("Model:", response.model)
                    print("Finish reason:", response.choices[0].finish_reason)
                    print("System prompt:", chosen_prompt)
                return
        raise RuntimeError("Maximum iterations reached without a final model response.")
    except RuntimeError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
