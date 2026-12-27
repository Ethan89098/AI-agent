import os

schema_write_file = {
    "type" : "function",
    "function":{
        "name": "write_file",
        "description": "Writes or overwrites a file with the specified content",
        "parameters":{
            "required": ["file_path","content"],
            "type": "object",
            "properties": {
                "file_path":{
                    "type": "string",
                    "description": "file path"
                },
                "content":{
                    "type": "string",
                    "description": "The content to write to the file",
                }
            }
        }
    }
}



def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        shared = os.path.commonpath([working_dir_abs, target_dir])

        matches = shared == working_dir_abs

        if not matches:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        parent_dir = os.path.dirname(target_dir)
        os.makedirs(parent_dir, exist_ok = True)

        with open(target_dir, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
