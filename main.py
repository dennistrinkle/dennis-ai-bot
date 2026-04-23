import os, argparse, time
from dotenv import load_dotenv
from google import genai
from google.genai import types, errors
from prompts import system_prompt
from functions.call_function import available_functions, call_function
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from functions.write_file_content import write_file_content

function_map = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "run_python_file": run_python_file,
    "write_file_content": write_file_content,
}

def call_gemini_with_retry(client, model_id, contents, config):
    max_retries = 10
    for attempt in range(max_retries):
        try:
            return client.models.generate_content(
                model=model_id,
                contents=contents,
                config=config
            )
        except (errors.ClientError, errors.ServerError) as e:
            if hasattr(e, 'code') and e.code in [429, 503]:
                wait_time = 60 + (attempt * 5)
                print(f"\n[API {e.code}] High demand or quota hit. Waiting {wait_time}s to retry (Attempt {attempt +1}/{max_retries})...")
                time.sleep(wait_time)
            else:
                raise e
    raise Exception("Could not complete request after multiple retries.")

def main():
    load_dotenv()

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY not found. Please ensure it is set in your .env file."
        )

    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    gen_config = types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt,
        temperature=0
    )

    max_iterations = 20

    for i in range(max_iterations):
        if args.verbose:
            print(f"\n[Iteration {i + 1}] Calling Gemini...")

        response = call_gemini_with_retry(
            client,
            "gemini-2.5-flash",
            messages,
            gen_config
        )

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        else:
            print("No candidates returned from the model.")
            break

        if response.function_calls:
            function_results = []

            for function_call in response.function_calls:
                function_call_result = call_function(function_call, function_map, verbose=args.verbose)

                function_results.append(function_call_result.parts[0])

            messages.append(types.Content(role="tool", parts=function_results))

            continue

        if response.text:
            print(f"\n{response.text}")
            break

    else:
        print(f"\n[Error] The agent failed to reach a final response within {max_iterations} iterations.")
        import sys
        sys.exit(1)

    if args.verbose:
        print(f"\n--- Metadata ---")
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
        main()
