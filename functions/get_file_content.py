import os
def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        MAX_CHARS = 10000
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        s = str()
        with open(target_dir, "r") as f:
            s += f.read(MAX_CHARS)
            if f.read(1):
                s += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return s
    except Exception as e:
        return f'Error: {e}'

schema_get_file_content = {
        "type": "function",
        "function": {
            "name": "get_file_content",
            "description": "Reads and returns the content of a specified file, constrained to the working directory",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "Path to the file whose content should be read, relative to the working directory",
                    },
                },
            },
        },
    }