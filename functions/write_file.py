import os

from functions.utils import is_path_valid


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        valid_target, target_file_path = is_path_valid(working_directory, file_path)

        if not valid_target:
            return f'Error: Cannot write to "{file_path} as it is outside the permitted working directory'

        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is directory'

        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)

        with open(target_file_path, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )

    except Exception as e:
        return f"Error: {e}"
