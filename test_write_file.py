from functions.write_file import write_file

print(f"result A: {write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")}")
print(f"result B: {write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")}")
print(f"result C: {write_file("calculator", "/tmp/temp.txt", "this should not be allowed")}")
