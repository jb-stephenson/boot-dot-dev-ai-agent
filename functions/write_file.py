import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes content to a file at the specified path relative to the working directory, creating directories as needed",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "The content to write to the file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:

    working_dir_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.abspath(os.path.join(working_dir_abs, file_path))
    valid_file_path = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs

    if not valid_file_path:
        return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(file_path_abs):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    os.makedirs(os.path.dirname(file_path_abs), exist_ok=True)
    with open(file_path_abs, 'w') as f:
        f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
