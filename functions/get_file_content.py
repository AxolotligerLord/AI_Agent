import os
from .config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        absolute = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(absolute, file_path))
        if  os.path.commonpath([target, absolute]) != absolute:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(target):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(target, "r") as f:
            contents = f.read(MAX_CHARS)
            if f.read(1):
                contents += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return contents
    except Exception as e:
        return f"Error: {e}"
