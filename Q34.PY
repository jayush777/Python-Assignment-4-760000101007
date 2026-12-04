def count_case(s):
    upper = 0
    lower = 0

    for char in s:
        if char.isupper():
            upper += 1
        elif char.islower():
            lower += 1

    return upper, lower

# Example
text = "Hello World"
u, l = count_case(text)

print("Uppercase characters:", u)
print("Lowercase characters:", l)