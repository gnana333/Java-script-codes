num =int(input("Enter the number:"))
total = 0
while num>0:
    total = total+ num % 10
    num = num//10
print(total)    