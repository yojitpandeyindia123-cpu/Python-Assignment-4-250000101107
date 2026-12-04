def large(nums):
    res=nums[0]
    for n in nums:
        if n>res:
            res=n
    return res
nums = [25, 8, 42, 16, 3]
print("Largest element:", large(nums))
