def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b      
def divide(a, b):
    return a / b 

def main():
    while (True):
        a =float (input("First Number: "))
        op = input ("Operator (+ - * /)")
        b = float(input ("Second Number: "))
        if op == "+":
            print(add(a,b))
        if op == "-":
            print(subtract(a,b))
        if op == "*":
            print(multiply(a,b))
        if op == "/":
            print(divide(a,b))
        else:
            print("Unknown operator")

if __name__ == "__main__":
    main()
