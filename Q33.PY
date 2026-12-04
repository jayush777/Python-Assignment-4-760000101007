def largest_element(numbers):
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest

# Example
my_list = [10, 25, 45, 15, 30]
print("Largest element =", largest_element(my_list))