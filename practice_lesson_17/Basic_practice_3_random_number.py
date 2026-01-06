import random


# Function to generate a random number between 1 and 10,000
def generate_random_number():
    return random.randint(1, 10000)


rand_num1 = generate_random_number()
rand_num2 = generate_random_number()
rand_num3 = generate_random_number()
rand_num4 = generate_random_number()
print(f"Random number generated: {rand_num1}, {rand_num2}, {rand_num3}, {rand_num4}")
