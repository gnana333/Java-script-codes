def is_anagram(a,b):
    if sorted(a) == sorted(b):
        return True
    else:
        return False
print(is_anagram("listen","silent"))``