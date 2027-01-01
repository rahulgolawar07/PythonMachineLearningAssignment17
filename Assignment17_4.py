def additionFactors(num):
    factor = 0
    for i in range(1,num):
        if num % i == 0:
            factor = factor + i
    return factor

def main():
    no = int(input("Enter number:"))
    result = additionFactors(no)
    print(result)

if __name__ == "__main__":
    main()
