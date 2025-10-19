import os
from google.genai import types

MAX_CHARS = 10000

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read file contents inside the file at the specified file path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file from which contents are read, relative to the working directory.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    
    file_content_string = ""

    try:
        working_dir_abs_path = os.path.abspath(working_directory)
        full_path = os.path.join(working_directory, file_path)
        full_abs_path = os.path.abspath(full_path)


        if not full_abs_path.startswith(working_dir_abs_path):
            file_content_string = f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
            return file_content_string

        if not os.path.isfile(full_abs_path):
            file_content_string = f'Error: File not found or is not a regular file: "{file_path}"'
            return file_content_string

        with open(full_abs_path, "r") as f:
            file_content_string = f.read(MAX_CHARS + 1)

        if len(file_content_string) > MAX_CHARS:
            file_content_string = file_content_string[:-1]
            file_content_string += f'[...File "{file_path}" truncated at 10000 characters]'
    except Exception as e:
            file_content_string = f"Error: {e}"
    finally:
        return file_content_string
    