def max_and_min(arr):
    min = arr[0]
    max = arr[0]
    for i in range(len(arr)):
        if arr[i] <= min:
            min = arr[i]
    for j in range(len(arr)):
        if arr[j] >= max:
            max = arr[j]
    print("minimum and maximum number is",min,max)

a = [51,21,33,45,55,22,]
max_and_min(a)

    