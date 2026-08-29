def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

if __name__ == "__main__":
    print("DevOps CI Application")
    print("2 + 3 =", add(2, 3))
    print("5 - 2 =", subtract(5, 2))

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
