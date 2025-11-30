# Program to swap three numbers

# Taking input from user
a = int(input("Enter first number (a): "))
b = int(input("Enter second number (b): "))
c = int(input("Enter third number (c): "))

# Show numbers before swapping
print("\nBefore swapping:")
print("a =", a, "b =", b, "c =", c)

# Swapping
a, b, c = b, c, a

# Show numbers after swapping
print("\nAfter swapping:")
print("a =", a, "b =", b, "c =", c)
