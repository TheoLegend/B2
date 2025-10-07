def setOrNot(number, n):
    
    mask = 1 << (n - 1)

    if number & mask:
        print("SET")
    else:
        print("NOT SET")


number = int(input("Enter the number: "))
n = int(input("Enter the bit position to check (1-based): "))
setOrNot(number, n)
