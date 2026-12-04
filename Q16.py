def great(a, b, c):
    if a>=b and a>=c:
        print("Greatest number:", a)
    elif b>=c:
        print("Greatest number:", b)
    else:
        print("Greatest number:", c)
a = int(input("Enter the first number:: "))
b = int(input("Enter the second number:: "))
c = int(input("Enter the third number:: "))
great(a, b, c)
