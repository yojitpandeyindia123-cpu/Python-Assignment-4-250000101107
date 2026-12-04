def count(s):
    c=0
    for ch in s.lower():
        if ch in "aeiou":
            c+=1
    return c
s = input("Enter a string:: ")
print("Number of vowels:", count(s))
