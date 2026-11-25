import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        absolute = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(absolute, file_path))
        if  os.path.commonpath([target, absolute]) != absolute:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        elif os.path.isdir(target):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(file_path, exist_ok=True)
        with open(target, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "writes specified content to a file in a specified directory relative to the working directory, giving information on how many characters were written.",
        "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "The path to the file that needs to be written to, relative to the working directory.",
                        },
                    "content": {
                        "type": "string",
                        "description": "The content that will be written onto the file"
                        },
                    },
                "required": ["file_path", "content"],
            },
        },
    }
