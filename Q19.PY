# Program to check whether a string is palindrome or not

def palindrome(s):
    if s == s[::-1]:
        print(s, "is a Palindrome")
    else:
        print(s, "is not a Palindrome")

# Function call
palindrome("madam")