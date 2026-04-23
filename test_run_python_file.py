from functions.run_python_file import run_python_file

# Case 1: Run main.py with no arguments (Usage instructions)
print("--- Test 1: Usage Instructions ---")
result1 = run_python_file("calculator", "main.py")
print(result1)
print("-" * 30)

# Case 2: Run main.py with a calculation argument
print("\n--- Test 2: Calculation (3 + 5) ---")
result2 = run_python_file("calculator", "main.py", ["3 + 5"])
print(result2)
print("-" * 30)

# Case 3: Run the internal calculator tests
print("\n--- Test 3: Internal Tests ---")
result3 = run_python_file("calculator", "tests.py")
print(result3)
print("-" * 30)

# Case 4: Security Check (Outside working directory)
print("\n--- Test 4: Security Violation ---")
result4 = run_python_file("calculator", "../main.py")
print(result4)
print("-" * 30)

# Case 5: Non-existent file
print("\n--- Test 5: Missing File ---")
result5 = run_python_file("calculator", "nonexistent.py")
print(result5)
print("-" * 30)

# Case 6: Wrong file type
print("\n--- Test 6: Not a Python File ---")
result6 = run_python_file("calculator", "lorem.txt")
print(result6)
print("-" * 30)
