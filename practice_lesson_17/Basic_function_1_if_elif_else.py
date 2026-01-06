

## This program checks if a number is positive or negative
# set a number
num1 = 1
# num1 = -3
# num1 = 0
# num1 = 7

# check if the number is positive or negative
if (num1 > 0) and (num1 % 2 == 0):
    print("The number is positive")
    print("The number is even")
elif   (num1 > 0) and (num1 % 2 != 0):
    print("The number is positive")
    print("The number is odd")
elif num1 == 0:
    print("The number is zero")
else:
    print("The number is negative")