import os
import subprocess
schema_run_python_file = {
    "type": "function",
    "function":{
        "name":"run_python_file",
        "description": "Executes a Python file with optional arguments and returns its output",
        "parameters":{
            "required": ["file_path"],
            "type": "object",
            "properties":{
                "file_path":{
                    "type":"string",
                    "description": "path to file"
                },
                "args":{
                    "type":"array",
                    "items":{
                        "type,":"string"
                    },
                    "description": "Optional list of arguments to pass to the script",
                    }


                }
            }
            }
        }



def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        shared = os.path.commonpath([working_dir_abs, target_dir])

        matches = shared == working_dir_abs

        if not matches:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_dir.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'


        command = ["python", target_dir]
        if args:
            command.extend(args)
        result = subprocess.run(
        command,
        cwd=working_dir_abs,
        capture_output = True,
        text = True,
        timeout = 30,
        )

        parts = []
        if result.returncode != 0:
            parts.append(f"Process exited with code {result.returncode}")
        if not result.stdout and not result.stderr:
            parts.append("No output produced")
        else:
            if result.stdout:
                parts.append(f"STDOUT: {result.stdout}")
            if result.stderr:
                parts.append(f"STDERR: {result.stderr}")
        return "\n".join(parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"
