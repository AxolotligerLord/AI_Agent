import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        absolute = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(absolute, directory))
        if  os.path.commonpath([target, absolute]) != absolute:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        elif not os.path.isdir(target):
            return f'Error: "{directory}" is not a directory'
        else:
            print(f'Success: "{directory}" is within the working directory')
        contents = os.listdir(target)
        file_info: list[str] = [f"Result for {directory}:"]
        for content in contents:
            path = os.path.join(target, content)
            file_info.append(f" - {content}: file_size={os.path.getsize(path)} bytes, is_dir={os.path.isdir(path)}")
        return "\n".join(file_info)
    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "returns a joined string of files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "the path to the directory to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
            "required": ["directory"],
        },
    },
}
