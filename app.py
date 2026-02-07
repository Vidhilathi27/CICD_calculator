from calculator import add ,subtract,multiply,divide

def main():
    print("Simple Calculator")
    print("Choose operation: + - * /")

    operations =input("Enter Operator:")
    a =int(input("Enter first number:"))
    b =int(input("Enter second number:"))

    if operations == "+":
        print("Result:",add(a,b))
    elif operations == "-":
        print("Result:",subtract(a,b))
    elif operations == "*":
        print("Result:",multiply(a,b))
    elif operations == "/":
        print("Result:",divide(a,b))
    else:
        print("Invalid operator")
