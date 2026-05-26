from functions.get_file_content import get_file_content

result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}\nlorem.txt truncated: {'truncated' in result}")

print(f"result A:\n{get_file_content("calculator", "main.py")}")
print(f"result B:\n{get_file_content("calculator", "pkg/calculator.py")}")
print(f"result C:\n{get_file_content("calculator", "/bin/cat")}")
print(f"result D:\n{get_file_content("calculator", "pkg/does_not_exist.py")}")