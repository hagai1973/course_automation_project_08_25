# list 1
list_1 = [1, 2, 3, 4, 5, 'moshe', 3.14, True]

print("List 1:", list_1)

print(f"First element: {list_1[0]}")

list_1[0] = 10
print("Modified List 1:", list_1)

# tuple 1
tuple_1 = (1, 2, 3, 4, 5, 'moshe', 3.14, True)
print("Tuple 1:", tuple_1)
print(f"First element of Tuple 1: {tuple_1[0]}")
tuple_1[0] = 10  # This will raise an error because tuples are immutable