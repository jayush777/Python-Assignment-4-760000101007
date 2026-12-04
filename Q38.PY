# Global variable
x = 10

def show():
    # Local variable
    x = 20
    print("Local variable x =", x)

# Function call
show()

print("Global variable x =", x)