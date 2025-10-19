import os

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite any file provided with the provided content. The file to be written is constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path at which the file will be written or overwritten",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content that will be written or overwritten to the file at file path.",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    
    response = ""

    try:    
        full_path = os.path.join(working_directory, file_path)
        full_abs_path = os.path.abspath(full_path)
        working_dir_abs_path = os.path.abspath(working_directory)

        if not full_abs_path.startswith(working_dir_abs_path):
            response = f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
            return response

        with open(full_abs_path, "w") as f:
            f.write(content)

        response += f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        response += f'Error: {e}'

    return response
