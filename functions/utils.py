import os


def is_path_valid(working_directory: str, path: str) -> tuple[bool, str]:
    # absolute path to work dir
    working_dir_abs = os.path.abspath(working_directory)
    # absolute path to target
    target_path = os.path.normpath(os.path.join(working_dir_abs, path))
    # validate that target dir TRULLY IS IN target_dir path by finding common path
    return (
        os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs,
        target_path,
    )
