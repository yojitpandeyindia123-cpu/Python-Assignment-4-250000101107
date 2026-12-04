def count(s):
    u=0
    lw=0
    for ch in s:
        if ch.isupper():
            u+=1
        elif ch.islower():
            lw+=1
    return u,lw
s = input("Enter a string:: ")
u,lw = count(s)
print("Number of uppercase characters:", u)
print("Number of lowercase characters:", lw)
