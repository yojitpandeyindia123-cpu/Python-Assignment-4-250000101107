def interest(p,r,t):
    return p*r*t/100
p = float(input("Enter the principal amount:: "))
r = float(input("Enter the rate[decimal]:: "))
t = float(input("Enter the time:: "))
print("Simple interest:", interest(p,r,t))
