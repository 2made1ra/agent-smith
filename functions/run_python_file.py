import os
import subprocess
from subprocess import CompletedProcess

from functions.utils import is_path_valid


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        valid_target, target_file_path = is_path_valid(working_directory, file_path)

        if not valid_target:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file_path]

        if args:
            command.extend(args)

        result: CompletedProcess = subprocess.run(
            command, cwd=working_directory, capture_output=True, text=True, timeout=30
        )

        output = ""

        if result.returncode != 0:
            output += f"Process exited with code {result.returncode}"
        if not result.stderr and not result.stdout:
            output += "No output produced"
        else:
            if result.stdout:
                output += f"STDOUT: {result.stdout}"
            if result.stderr:
                output += f"STDERR: {result.stderr}"

        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"
