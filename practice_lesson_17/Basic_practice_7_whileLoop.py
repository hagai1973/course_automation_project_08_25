import random
def generate_random_number():
    return random.randint(1, 100)

num = generate_random_number()
i = 1

while i <= num:
    print(i)
    i += 1