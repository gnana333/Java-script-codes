num = int(input("Enter the number: "))
if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("It's not a prime number")
            break
    else:
        print("It's a Prime number")
else:
    print("It's not a prime number")
