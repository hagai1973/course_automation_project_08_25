my_str = input("Enter a string: ")
str_length = len(my_str)
first_char = my_str[0]
last_char = my_str[-1]
middle_index = str_length // 2
middle_char = my_str[middle_index]

print(f"Length of the string: {str_length}")
print(f"First character: {first_char}")
print(f"Last character: {last_char}")
print(f"Middle character: {middle_char}")
print(f"String in uppercase: {my_str.upper()}")
print(f"String in lowercase: {my_str.lower()}")
print(f"Reversed string: {my_str[::-1]}")

