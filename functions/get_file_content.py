import os

from functions.utils import is_path_valid


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        valid_target_path, target_file_path = is_path_valid(
            working_directory, file_path
        )

        if not valid_target_path:
            return f'Error: Cannot read "{file_path} as it is outside the permitted working directory"'

        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        MAX_CHARS = 10000

        with open(target_file_path, "r") as f:
            file_content = f.read(MAX_CHARS)
            if f.read(1):
                file_content += f'[...File "{target_file_path}" truncated at {MAX_CHARS} characters]'

        return file_content

    except Exception as e:
        return f"Error: {e}"
