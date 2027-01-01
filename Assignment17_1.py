from Arithmetic import Add, Sub, Mult, Div

def main():
    num1 = int(input("Enter first number:"))
    num2 = int(input("Enter second number:"))
    ret1 = Add(num1,num2)
    print("Addition is:", ret1)
    ret2 = Sub(num1,num2)
    print("Substraction is:", ret2)
    ret3 = Mult(num1,num2)
    print("Multiplication is:", ret3)
    ret4 = Div(num1,num2)
    print("Division is:", ret4)

if __name__  == "__main__":
    main()