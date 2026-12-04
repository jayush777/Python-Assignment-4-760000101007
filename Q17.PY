# Program to calculate factorial of a number

def factorial(num):
    fact = 1
    for i in range(1, num + 1):
        fact = fact * i

    print("Factorial of", num, "is:", fact)

# Function call
factorial(5)