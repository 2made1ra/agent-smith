import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types


def generate_content(
    client: genai.Client, messages: list[types.Content]
) -> types.GenerateContentResponse:
    try:
        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=messages,
        )
        return response
    except errors.ClientError as e:
        raise RuntimeError(f"Client error {e.code}: {e.message}")
    except errors.ServerError as e:
        raise RuntimeError(f"Server error {e.code}: {e.message}")


def get_agent_response(
    user_prompt: str,
    response_text: str | None,
    prompt_usage: int | None,
    response_usage: int | None,
    verbose_flag: bool,
) -> str | None:
    if not response_text:
        raise RuntimeError("API returned no response text")
    if not verbose_flag:
        return response_text
    console_output = (
        f"User prompt: {user_prompt}\n"
        f"Prompt tokens: {prompt_usage}\n"
        f"Response tokens: {response_usage}\n"
    )
    return console_output + response_text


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
    response = generate_content(client, messages)

    if not response.usage_metadata:
        raise RuntimeError("API returned no usage_metadata")

    prompt_tokens: int | None = response.usage_metadata.prompt_token_count
    response_tokens: int | None = response.usage_metadata.candidates_token_count

    output_str = get_agent_response(
        user_prompt, response.text, prompt_tokens, response_tokens, args.verbose
    )

    print(output_str)


if __name__ == "__main__":
    main()
