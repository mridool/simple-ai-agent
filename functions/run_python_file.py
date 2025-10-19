import os
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute a python file with optional arguments. The python file is constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python file path that is executed",
            ),
            "args": types.Schema(
                type=types.Type.OBJECT,
                description="Optional arguments array that will be passed to the python file being executed",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    response = ""

    try:    
        full_path = os.path.join(working_directory, file_path)
        full_abs_path = os.path.abspath(full_path)
        working_dir_abs_path = os.path.abspath(working_directory)

        if not full_abs_path.startswith(working_dir_abs_path):
            response = f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
            return response

        if not os.path.exists(full_abs_path):
            response = f'Error: File "{file_path}" not found.'
            return response
        
        if not file_path.endswith(".py"):
            response = f'Error: "{file_path}" is not a Python file.'
            return response



        completed_process = subprocess.run(["python", f"{full_abs_path}", *args], capture_output=True, timeout=30, cwd=working_dir_abs_path)
        
        if completed_process.stdout:
            response += f"STDOUT:{completed_process.stdout}\n"
        else:
            response += f"No output produced."
        
        if completed_process.stderr:
            response += f"STDERR:{completed_process.stderr}\n"

        if completed_process.returncode != 0:
            response += f"Process exited with code {completed_process.returncode}"
        
    except Exception as e:
        response += f"Error: executing Python file:{e}"
    
    return response
        
