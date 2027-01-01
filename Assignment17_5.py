def checkPrime(num):
    if num > 1:
        for i in range(2,num):
            if num % i == 0:
                print("It is not a prime number")
                break
        else:
            print("It is a prime number")
    else:
        print("It is not a prime number")

def main():
    no = int(input("Enter number:"))
    checkPrime(no)

if __name__  == "__main__":
    main()
