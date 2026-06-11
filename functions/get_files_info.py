import os

from functions.utils import is_path_valid


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        valid_target_dir, target_dir = is_path_valid(working_directory, directory)

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        entries_info: list[str] = []

        for entity in os.listdir(target_dir):
            full_path = os.path.join(target_dir, entity)
            file_size = os.path.getsize(full_path)
            is_dir = os.path.isdir(full_path)
            entries_info.append(
                f"- {entity}: file_size={file_size} bytes, is_dir={is_dir}"
            )

        return "\n".join(entries_info)

    except Exception as e:
        return f"Error: {e}"
