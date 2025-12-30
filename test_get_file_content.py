from config import MAX_CHARS
from functions.get_file_content import get_file_content

content = get_file_content("calculator", "lorem.txt")

if len(content) > MAX_CHARS and content.endswith(
    f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]'
):
    print("Content truncated correctly")

print(get_file_content("calculator", "main.py"))
print(get_file_content("calculator", "pkg/calculator.py"))
print(get_file_content("calculator", "/bin/cat"))
print(get_file_content("calculator", "pkg/does_not_exist.py"))
