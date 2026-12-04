# Program to count vowels in a string

def count_vowels(s):
    count = 0
    for ch in s:
        if ch.lower() in "aeiou":
            count = count + 1

    print("Total number of vowels:", count)

# Function call
count_vowels("Hello Python")