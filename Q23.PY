# Program to calculate the average of a list

def average(numbers):
    total = sum(numbers)
    avg = total / len(numbers)
    print("Average of the list is:", avg)

# Function call
average([10, 20, 30, 40, 50])