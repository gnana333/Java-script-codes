arr = ['a','e','i','o','u']
st = input()
count = 0
for i in st:
    if i in arr:
        count = count + 1
print(count)