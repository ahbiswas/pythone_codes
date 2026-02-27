def custom_sort_no_module(nums):
    freq = {}
    for n in nums:
        if n in freq:
            freq[n] += 1
        else:
            freq[n] = 1
    return sorted(nums, key=lambda x: (freq[x], -x))
nums = [4, 4, 2, 2, 3, 3, 3, 1]
result = custom_sort_no_module(nums)
print(result)  
