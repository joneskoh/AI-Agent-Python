import os, sys, argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.call_function import available_functions, call_function

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("No api key")
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    client = genai.Client(api_key=api_key)

    if args.verbose:
            print(f"User prompt: {args.user_prompt}")

    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt)
        )

        if response.candidates is not None:
            for candidate in response.candidates:
                messages.append(candidate.content)
        
        if response.usage_metadata is None:
            raise RuntimeError("Gemini API response appears to be malformed")
        metadata_prompt = response.usage_metadata.prompt_token_count
        metadata_response = response.usage_metadata.candidates_token_count

        if args.verbose:
            print(f"Prompt tokens: {metadata_prompt}")
            print(f"Response tokens: {metadata_response}")
        if response.function_calls is not None:
            function_results = []
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, verbose=args.verbose)
                if not function_call_result.parts:
                    raise Exception("No parts returned from function call")
                if function_call_result.parts[0].function_response is None:
                    raise Exception("No function response in function call result")
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("Empty response from function call")
                function_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(f"Response:\n{response.text}")
            break
        
    else:
        print("Max iterations reached")
        sys.exit(1)

if __name__ == "__main__":
    main()
