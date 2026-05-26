from functions.run_python_file import run_python_file

print(f"result A: {run_python_file("calculator", "main.py")}")
print(f"result B: {run_python_file("calculator", "main.py", ["3 + 5"])}")
print(f"result C: {run_python_file("calculator", "tests.py")}")
print(f"result D: {run_python_file("calculator", "../main.py")}")
print(f"result E: {run_python_file("calculator", "nonexistent.py")}")
print(f"result F: {run_python_file("calculator", "lorem.txt")}")
