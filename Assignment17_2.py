def printPattern(num):
    for i in range(num):
        for j in range(num):
            print("*", end="  ")
        print()

def main():
    no = int(input("Enter number:"))
    printPattern(no)

if __name__ == "__main__":
    main()
