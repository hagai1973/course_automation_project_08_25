

numbers = [2, 6, 3, 8, 5, 1, 4, 7]


print(numbers[0])  # Output: 2
print(numbers[-1])  # Output: 8


numbers_length = len(numbers)
print("Length of numbers list:", numbers_length)  # Output: 8
numbers.append(numbers_length)

print("Updated numbers list:", numbers)  # Output: [2, 6, 3, 8, 5, 1, 4, 7, 8]