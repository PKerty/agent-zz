import os
from google.genai import types


def write_file(working_directory, file_path, content):
    og_file_path = file_path
    working_directory = os.path.abspath(working_directory)
    file_path = os.path.normpath(os.path.join(working_directory, file_path))
    if not os.path.commonpath([working_directory, file_path]) == working_directory:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(file_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w") as file:
            file.write(content)
            return f'Successfully wrote to "{og_file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {str(e)}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description=f"Writes the content to the file specified by file_path, relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file path to the file to get the content from, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING, description="The content to write to the file."
            ),
        },
        required=["file_path", "content"],
    ),
)
