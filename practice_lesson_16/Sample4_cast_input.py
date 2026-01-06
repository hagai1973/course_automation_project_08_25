
your_birth_year = input("Please enter your birth year: ")
is_under_18 = ((2025- int(your_birth_year)) > 18) # Convert (cast) input string to integer for comparison
print("Are you above 18 years old?", is_under_18)

your_address = input("Please enter your address: ")
print("Your address is:", your_address)