import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

from functions.call_function import available_functions, call_function
from prompts import system_prompt


def generate_content(
    client: genai.Client, messages: list[types.Content]
) -> types.GenerateContentResponse:
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt, tools=[available_functions]
            ),
        )
        return response
    except errors.ClientError as e:
        raise RuntimeError(f"Client error {e.code}: {e.message}")
    except errors.ServerError as e:
        raise RuntimeError(f"Server error {e.code}: {e.message}")


def handle_function_calls(
    function_calls: list[types.FunctionCall],
    verbose_flag: bool,
) -> list[types.Content]:
    results = []
    for call_func in function_calls:
        result = call_function(call_func, verbose_flag)
        parts = result.parts
        if not parts:
            raise RuntimeError(
                f"Expected tool call parts in model response, got None. "
                f"Role: {result.role}"
            )
        func_response = parts[0].function_response
        if not func_response:
            raise RuntimeError("No function response from tool execute")
        if not func_response.response:
            raise RuntimeError(".response field is None")
        print(f"-> {func_response.response}")
        results.append(result)
    return results


def build_verbose_output(
    user_prompt: str,
    metadata: types.GenerateContentResponseUsageMetadata,
    response_text: str,
) -> str:
    return (
        f"User prompt: {user_prompt}\n"
        f"Prompt tokens: {metadata.prompt_token_count}\n"
        f"Response tokens: {metadata.candidates_token_count}\n" + response_text
    )


def get_agent_response(
    user_prompt: str,
    response: types.GenerateContentResponse,
    verbose_flag: bool,
) -> str | None:
    if not response.usage_metadata:
        raise RuntimeError("API returned no usage_metadata")

    if not response.text:
        raise RuntimeError("API returned no response text")

    if not verbose_flag:
        return response.text

    return build_verbose_output(user_prompt, response.usage_metadata, response.text)


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument(
        "--verbose",
        action="store_true",
    )
    args = parser.parse_args()

    user_prompt: str = args.user_prompt

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("enviroment variable wasn't found")

    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)])
    ]

    client = genai.Client(api_key=api_key)

    for _ in range(20):
        response = generate_content(client, messages)

        for candidate in response.candidates:
            messages.append(candidate.content)

        if response.function_calls:
            tool_results = handle_function_calls(response.function_calls, args.verbose)
            func_results = [x.parts[0] for x in tool_results if x.parts]

            messages.append(types.Content(role="user", parts=func_results))

        else:
            output_str = get_agent_response(user_prompt, response, args.verbose)
            print(output_str)
            break
    else:
        print("Error: maximum iterations reached without a final response")
        exit(1)


if __name__ == "__main__":
    main()
