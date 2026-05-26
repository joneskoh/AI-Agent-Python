from functions.get_files_info import get_files_info

print(f"result A: {get_files_info("calculator", ".")}")
print(f"result B: {get_files_info("calculator", "pkg")}")
print(f"result C: {get_files_info("calculator", "/bin")}")
print(f"result D: {get_files_info("calculator", "../")}")
print(f"result E: {get_files_info("calculator", "main.py")}")