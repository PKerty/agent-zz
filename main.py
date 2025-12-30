import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt_b
from functions.call_function import available_functions, call_function


def print_verbose(metadata, prompt):
    print(f"User prompt: {prompt}")
    print(f"Prompt tokens: {metadata.prompt_token_count}")
    print(f"Response tokens: {metadata.candidates_token_count}")


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable is not set.")
    parser = argparse.ArgumentParser(description="zz agent (itz leapzz)")
    parser.add_argument(
        "user_prompt",
        type=str,
        help="Prompt to send to the model",
    )
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    prompt = args.user_prompt

    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

    client = genai.Client(api_key=api_key)
    max_iterations_reached = True
    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt_b
            ),
        )
        if not response.usage_metadata:
            raise RuntimeError("API request failed")

        ### append conversation
        if response.candidates and len(response.candidates) > 0:
            for candidate in response.candidates:
                messages.append(candidate)

        if response.function_calls:
            responses = []
            for function_call in response.function_calls:
                function_call_result = call_function(function_call)
                if (
                    not function_call_result.parts
                    or len(function_call_result.parts) == 0
                ):
                    raise Exception("Function call returned no parts")
                if not function_call_result.parts[0].function_response:
                    raise Exception("Function call returned empty part")
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("Function call returned empty response")
                responses.append(function_call_result.parts[0])
                if args.verbose:
                    print(
                        f"-> {function_call_result.parts[0].function_response.response}"
                    )
            messages.append(types.Content(role="user", parts=responses))
        else:
            if args.verbose:
                print_verbose(response.usage_metadata, prompt)
            print(response.text)
            max_iterations_reached = False
            break
    if max_iterations_reached:
        print("Max iterations reached without a final response.")
        exit(1)


if __name__ == "__main__":
    main()
