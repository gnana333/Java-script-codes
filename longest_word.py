sentence= "I am preparing for my Python coding round"
words = sentence.split()
print(words)
longest_word = max(words, key=len)
print(longest_word)