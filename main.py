import argparse
import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function
import sys
def main():




    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("run time error")
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()
        # Now we can access `args.user_prompt`
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
        ]

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
)

    for _ in range(20):
        response = client.chat.completions.create(
        model="openrouter/free",
        messages = messages,
        tools=available_functions,)
        message = response.choices[0].message
        messages.append(message)

        if not message.tool_calls:
            print(message.content)
            break
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call)
            messages.append(result_message)
    else:
        print("Agent has hit its iteration limit")
        sys.exit(1)

    if response.usage is None:
        raise RuntimeError("run time error")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}\nResponse tokens: {response.usage.completion_tokens}")





if __name__ == "__main__":
    main()
