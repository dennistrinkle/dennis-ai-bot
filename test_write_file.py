from functions.write_file_content import write_file

print("Test 1:")
result1 = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print(result1)

print("\nTest 2:")
result2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print(result2)

print("\nTest3:")
result3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print(result3)
