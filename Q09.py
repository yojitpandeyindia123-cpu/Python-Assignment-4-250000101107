import math
n = float(input("Enter the angle in degrees:: "))
r = math.radians(n)
print("Sine:", round(math.sin(r), 4))
print("Cosine:", round(math.cos(r), 4))
if n==90:
    print("Tangent: Undefined")
else:
    print("Tangent:", round(math.tan(r), 4))
