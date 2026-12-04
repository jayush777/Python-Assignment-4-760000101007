# Program to calculate the sum of digits of a number

def sum_digits(num):
    total = 0
    while num > 0:
        digit = num % 10
        total = total + digit
        num = num // 10

    print("Sum of digits is:", total)

# Function call
sum_digits(1234)