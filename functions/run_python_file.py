from operator import contains
import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        absolute = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(absolute, file_path))
        if  os.path.commonpath([target, absolute]) != absolute:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(target):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        elif not target.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target]
        if args is not None:
            command.extend(args)
        process = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output_string: list[str] = []
        if process.returncode != 0:
            output_string.append(f"Process exited with code {process.returncode}")
        if f"{process.stdout}{process.stderr}" == "":
            output_string.append("No output produced")
        else:
            output_string.append(f"STDOUT:{process.stdout}\nSTDERR:{process.stderr}")
        output = "\n".join(output_string)
        return output
    except Exception as e:
        return f"Error: executing {file_path}: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "runs a file in a specified directory relative to the working directory, providing the output of the function",
        "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "The path to the file to run, relative to the working directory.",
                    },
                    "args": {
                        "type": "array",
                        "items": "string",
                        "description": "additional commands for running the program.",
                    },
                },
                "required": ["file_path"],
            },
        },
    }
