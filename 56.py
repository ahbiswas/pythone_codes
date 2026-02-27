def find_missing(nums, n):
    missing = []
    for i in range(1, n + 1):
        if i not in nums:   
            missing.append(i)
    return missing
nums = [1, 2, 4, 6]
n = nums[-1]
print(find_missing(nums, n))
