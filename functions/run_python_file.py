import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python file at the specified path relative to the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of command-line arguments to pass to the Python file",
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    working_dir_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.abspath(os.path.join(working_dir_abs, file_path))
    valid_file_path = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs

    if not valid_file_path:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(file_path_abs):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if not file_path_abs.lower().endswith('.py'):
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", file_path_abs]
    if args != None:
        command.extend(args)

    result = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30
    )

    output = ''
    if result.returncode > 0:
        output += f'Process exited with code {result.returncode}\n'

    if result.stdout == None and result.stderr == None:
        output += 'No output produced'
    else:
        output += f'STDOUT: {result.stdout}\n'
        output += f'STDERR: {result.stderr}\n'

    return output
