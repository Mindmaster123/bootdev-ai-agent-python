def main():
    import os, argparse, sys
    from dotenv import load_dotenv
    from openai import OpenAI
    from functions.prompts import system_prompt
    from functions.call_function import available_functions, call_function
    import json

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    messages = messages

    for _ in range(20):
        response = client.chat.completions.create(messages=messages, model="openrouter/free", temperature=0,  tools=available_functions,)
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
        print(response.choices[0].message.content)
        message = response.choices[0].message
        messages.append(message)

        if not response.choices[0].message.tool_calls: return
        for tool_call in response.choices[0].message.tool_calls:
            result_message = call_function(tool_call, args.verbose)
            if not result_message["content"]: raise Exception(...)
            if args.verbose: print(f"-> {result_message['content']}")
            messages.append(result_message)
    print("Max iterations reached")
    sys.exit(1)

if __name__ == "__main__":
    main()
