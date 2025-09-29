def firstSetBit(n):
    count = 0

    while (n):
        if (n&1 == 1):
            break
        count +=1
        n >>= 1
    return count

print(firstSetBit(int(input("Enter a number: "))))