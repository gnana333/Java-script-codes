s = "I love python"
words = s.split(" ")
l = len(words)
for i in range(l):
    print(words[l-i-1],end=" ")
    