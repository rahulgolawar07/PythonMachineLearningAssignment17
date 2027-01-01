def numberOfDigit(num):
    count = 0
    while num > 0:
        num = num // 10
        count = count + 1
    print(count)

def main():
    no = int(input("Enter number:"))
    numberOfDigit(no)

if __name__ == "__main__":
    main()