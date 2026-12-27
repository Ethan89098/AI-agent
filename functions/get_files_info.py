import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)

        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        shared = os.path.commonpath([working_dir_abs, target_dir])
        matches = shared == working_dir_abs
        if not matches:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        names = []

        try:
            for name in os.listdir(target_dir):

                full_path = os.path.join(target_dir,name)
                size = os.path.getsize(full_path)
                is_or_not = os.path.isdir(full_path)
                names.append(f"- {name}: file_size={size} bytes, is_dir={is_or_not}")
            return "\n".join(names)
        except Exception as f:
            return f"Error: {f}"






    except Exception as e:
        return f"Error: {e}"
