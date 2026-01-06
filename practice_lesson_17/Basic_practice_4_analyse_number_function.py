def analyse_number(num):
    if (num > 0) and (num % 2 == 0):
        return "The number is positive and even"
    elif (num > 0) and (num % 2 != 0):
        return "The number is positive and odd"
    elif num == 0:
        return "The number is zero"
    else:
        return "The number is negative"

# Test the function with different numbers

test_numbers = [4, 7, 0, -3, 62, -1]
for number in test_numbers:
    result = analyse_number(number)
    print(f"Number: {number} -> {result}")