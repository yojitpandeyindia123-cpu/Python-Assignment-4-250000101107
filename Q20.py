def rev(s):
    res = ""
    for ch in s:
        res =ch+res
    return res
s = input("Enter a string:: ")
print("Reversed string:", rev(s))
