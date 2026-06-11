import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        # absolute path to work dir
        working_dir_abs = os.path.abspath(working_directory)
        # absolute path to target dir
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        # validate that target dir TRULLY IS IN target_dir path by finding common path
        valid_target_dir = (
            os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        )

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
