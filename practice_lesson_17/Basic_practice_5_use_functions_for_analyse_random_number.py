import random

def analyze_number(n: int) -> str:
    if n == 0:
        return "is 0"

    if n > 0:
        if n % 2 == 0:
            return "positive and even"
        else:
            return "positive and odd"

    return "is negative"

def generate_random_number():
    return random.randint(-10, 10)


rand_num1 = generate_random_number()
print(f"The number {rand_num1}: {analyze_number(rand_num1)}")