def total(n):
    res=0
    while n>0:
        res+=n%10
        n//=10
    return res
n = int(input("Enter a number:: "))
print("Sum of digits:", total(n))
