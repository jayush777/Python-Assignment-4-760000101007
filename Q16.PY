# Program to find the greatest among three numbers

def greatest(a, b, c):
    if a >= b and a >= c:
        print("Greatest number is:", a)
    elif b >= a and b >= c:
        print("Greatest number is:", b)
    else:
        print("Greatest number is:", c)

# Function call
greatest(10, 25, 15)