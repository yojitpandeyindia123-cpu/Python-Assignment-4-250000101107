def prime(n):
    for i in range(2,n):
        if n%i==0:
            return False
    return True
n = int(input("Enter a number greater than 1:: "))
if prime(n):
    print("The number is prime")
else:
    print("The number is not prime")
