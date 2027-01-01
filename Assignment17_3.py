def factorial(num):
    factor = 1
    for i in range(1,num+1):
        factor = factor * i
    return factor

def main():
    no = int(input("Enter number:"))
    result = factorial(no)
    print(result)

if __name__ == "__main__":
    main()