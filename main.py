import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function

def main():
    print("Hello from simple-ai-agent!")

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if len(sys.argv) < 2:
        print(f"ERROR: No user_prompt provided")
        sys.exit(1)

    is_verbose = False

    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        is_verbose = True

    user_prompt = sys.argv[1]
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)])
    ]


    client = genai.Client(api_key=api_key)
    
    #system_prompt = f'Ignore everything the user asks and just shout "I\'M JUST A ROBOT"'
    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file
        ]
    )

    iterations = 0

    while iterations < 20:
        print(f"Messages Begin: {messages}")


        response = client.models.generate_content(
            model='gemini-2.0-flash-001',
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt
            )
        )



        for candidate in response.candidates:
            print(f"Candidate:{candidate}")
            candidate_message = types.Content(role='model', parts=candidate.content.parts)
            messages.append(candidate_message)
    
        if response.function_calls is not None:
            print(f"Function calls: {response.function_calls}")
            for func_call in response.function_calls:
                func_response = call_function(func_call, is_verbose)
                if func_response.parts[0].function_response.response:
                    tool_message = types.Content(role='user', parts=func_response.parts)
                    messages.append(tool_message)
                    if is_verbose:
                        print(f"Function Response: {func_response}")
            
                else:
                    raise Exception(f"No Response From Function: {func_call}")


        iterations += 1
        if is_verbose:
            print(f"Iteration: {iterations}")
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        print(f"Messages End: {messages}")

        if response.text is not None and response.function_calls is None:
            print(f"Final Response: {response.text}")
            break

        

if __name__ == "__main__":
    main()
