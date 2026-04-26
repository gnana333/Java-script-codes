st = "swiss"
l = len(st)
for i in range(l):
    j = i+1
    if st[i] not in st[j:l-1]:
        print(st[i])
        break
else:
    print("No char that are non repeated")