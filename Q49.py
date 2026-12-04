import marksmod
nums = []
for i in range(5):
    n = float(input("Enter the marks of a subject:: "))
    nums.append(n)
print("Total marks:", marksmod.total(nums))
print("Average marks:", marksmod.average(nums))
