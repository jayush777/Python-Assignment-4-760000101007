# Program to find the largest element in a list

def largest(numbers):
    max_num = numbers[0]

    for i in numbers:
        if i > max_num:
            max_num = i

    print("Largest element is:", max_num)

# Function call
largest([10, 25, 5, 40, 15])