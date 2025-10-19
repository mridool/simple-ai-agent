import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    
    response_dir_name = "current" if directory == "." else "\'{directory}\'"
    response = f"Result for {response_dir_name} directory:\n"

    try:
        full_path = os.path.join(working_directory, directory)
        full_abs_path = os.path.abspath(full_path)
        working_dir_abs_path = os.path.abspath(working_directory)

        if not full_abs_path.startswith(working_dir_abs_path):
            response += f'\tError: Cannot list "{directory}" as it is outside the permitted working directory\n'
            return response

        if not os.path.isdir(full_abs_path):
            response += f'\tError: "{directory}" is not a directory\n'

        path_list = os.listdir(full_abs_path)

        for item in path_list:
            item_path = os.path.join(full_path, item)
            item_abs_path = os.path.abspath(item_path)
            item_size = os.path.getsize(item_abs_path)
            item_is_dir = False if os.path.isfile(item_abs_path) is True else True
            item_str = f"\t- {item}: file_size={item_size} bytes, is_dir={item_is_dir}\n"
            response += item_str
    except Exception as e:
        response += f'Error: {e}'
    finally:
        return response