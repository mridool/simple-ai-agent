from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

#response = get_files_info("calculator", ".")
#print(f"{response}")

#response = get_files_info("calculator", "pkg")
#print(f"{response}")

#response = get_files_info("calculator", "/bin")
#print(f"{response}")

#response = get_files_info("calculator", "../")
#print(f"{response}")

#response = get_file_content("calculator", "main.py")
#print(f"{response}")

#response = get_file_content("calculator", "pkg/calculator.py")
#print(f"{response}")

#response = get_file_content("calculator", "/bin/cat")
#print(f"{response}")

#response = get_file_content("calculator", "pkg/does_not_exist.py")
#print(f"{response}")

#response = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
#print(f"{response}")

#response = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
#print(f"{response}")

#response = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
#print(f"{response}")

response = run_python_file("calculator", "main.py")
print(f"{response}")

response = run_python_file("calculator", "main.py", ["3 + 5"])
print(f"{response}")

response = run_python_file("calculator", "tests.py")
print(f"{response}")

response = run_python_file("calculator", "../main.py")
print(f"{response}")

response = run_python_file("calculator", "nonexistent.py")
print(f"{response}")

response = run_python_file("calculator", "lorem.txt")
print(f"{response}")