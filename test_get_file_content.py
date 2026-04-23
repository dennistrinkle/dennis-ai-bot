from functions.get_file_content import get_file_content

result = get_file_content("calculator", "lorem.txt")

print("--- Testing lorem.txt ---")
print(f"Total characters received: {len(result)}")

print("Tail end of result:")
print(result[-100:])

result_2 = get_file_content("calculator", "main.py")

print("--- Testing main.py ---")
print(result_2)

result_3 = get_file_content("calculator", "pkg/calculator.py")

print("--- Testing pkg/calculator.py ---")
print(result_3)

result_4 = get_file_content("calculator", "/bin/cat")

print("--- Testing Security (/bin/cat) ---")
print(result_4)

result_5 = get_file_content("calculator", "pkg/missing.py")

print("--- Testing Missing File ---")
print(result_5)
