def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b
while True :
    select_operation = input("Select operation (1 :add, 2 :subtract, 3 :multiply, 4 :divide, 5 :exit): ")
    if select_operation == '5':
        print("Exiting the calculator.")
        break
    a,b = map(int, input("Enter Two numbers separated by space: ").split())

    if select_operation == '1':
        print(add(a,b))
    elif select_operation == '2':
        print(subtract(a,b))
    elif select_operation == '3':
        print(multiply(a,b))
    elif select_operation == '4':
        print(divide(a,b))
    else:
        print("Invalid operation. Please try again.")