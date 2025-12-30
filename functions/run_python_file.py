import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    og_file_path = file_path
    working_directory = os.path.abspath(working_directory)
    file_path = os.path.normpath(os.path.join(working_directory, file_path))
    if not os.path.commonpath([working_directory, file_path]) == working_directory:
        return f'Error: Cannot execute "{og_file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(file_path):
        return f'Error: "{og_file_path}" does not exist or is not a regular file'
    if not file_path.endswith(".py"):
        return f'Error: "{og_file_path}" is not a Python file'

    command = ["python", file_path]
    command.extend(args or [])
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            cwd=working_directory,
            timeout=30,
        )
        string = ""
        if result.returncode != 0:
            string += f"Process exited with code {result.returncode}\n"
        if result.stdout:
            string += f"STDOUT: {result.stdout}\n"
        if result.stderr:
            string += f"STDERR: {result.stderr}\n"
        if not result.stdout and result.stdout:
            string += "No output produced\n"
        return string
    except Exception as e:
        return f"Error: executing python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the python file indicated by the file_path, relative to the working directory, with arguments if any are provided",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file path to the file to get the content from, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="List of arguments to pass to the python file when executing it.",
            ),
        },
        required=["file_path"],
    ),
)
