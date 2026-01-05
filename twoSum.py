target1 = 6
nums1  = [2,4,5,3]

def twoSum(target,nums):
    vals = dict()
    for i,val in enumerate(nums):
        remainder = target - val
        if remainder in vals:
            return[vals[remainder],i]
        vals[val] = i
    return[]
    
example1 = twoSum(target1,nums1)
print(example1)