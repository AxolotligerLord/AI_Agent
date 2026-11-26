import os

from .config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        absolute = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(absolute, file_path))
        if os.path.commonpath([target, absolute]) != absolute:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(target):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(target, "r") as f:
            contents = f.read(MAX_CHARS)
            if f.read(1):
                contents += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
        return contents
    except Exception as e:
        return f"Error: {e}"


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "reads the contents of a file in a specified directory relative to the working directory, providing the contents of the file up to a maximum of 10000 Characters",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "the path to the file that needs to be read, relative to the working directory.",
                },
            },
            "required": ["file_path"],
        },
    },
}
