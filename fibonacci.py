def fibonacci(n):
    if n<0:
        print("Incorrect input")
    elif n==0 or n==1:
        return 0
    else:
        return fibonacci(n-1)+fibonacci(n-2)


print(fibonacci(10))