def pal(s):
    return s==s[::-1]
s = input("Enter a string:: ")
if pal(s):
    print("The string is a palindrome")
else:
    print("The string is not a palindrome")
