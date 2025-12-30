import os

from config import MAX_CHARS
from google.genai import types


def get_file_content(working_directory, file_path):
    og_file_path = file_path
    working_directory = os.path.abspath(working_directory)
    file_path = os.path.normpath(os.path.join(working_directory, file_path))
    if not os.path.commonpath([working_directory, file_path]) == working_directory:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(file_path, "r") as file:
            content = file.read(MAX_CHARS)
            if file.read(1):
                content += (
                    f'[...File "{og_file_path}" truncated at {MAX_CHARS} characters]'
                )
            return content
    except Exception as e:
        return f"Error: {str(e)}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Gets the content of a file (up to {MAX_CHARS} characters) specified by file_path, relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file path to the file to get the content from, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)
