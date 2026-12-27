import os
from config import MAX_CHARACTER

schema_get_file_content = {
    "type":"function",
    "function":{
        "name": "get_file_content",
        "description": "Gets file content",
        "parameters":{
            "required": ["file_path"],
            "type":"object",
            "properties":{
                "file_path":{
                    "type": "string",
                    "description": "File path",
                }
            }
        }
    }
}

def get_file_content(working_directory: str, file_path: str) -> str:
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
    shared = os.path.commonpath([working_dir_abs, target_dir])
    try:
        matches = shared == working_dir_abs
        if not matches:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        open_file = open(target_dir)
        read_file = open_file.read(MAX_CHARACTER)
        if open_file.read(1):
            read_file += f'[...File "{file_path}" truncated at {MAX_CHARACTER} characters]'
        return read_file
    except Exception as e:
        return f"Error: {e}"
