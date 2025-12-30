import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        if not os.path.isdir(directory):
            f'Error: "{directory}" is not a directory'
        working_directory = os.path.abspath(working_directory)
        target_directory = os.path.normpath(os.path.join(working_directory, directory))
        is_valid_target = (
            os.path.commonpath([working_directory, target_directory])
            == working_directory
        )
        if not is_valid_target:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        lines = []
        for item in os.listdir(target_directory):
            lines.append(
                f"- {item}: file_size={os.path.getsize(os.path.join(target_directory,item))}, is_dir={os.path.isdir(os.path.join(target_directory,item))}"
            )
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {str(e)}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
