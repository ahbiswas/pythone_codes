def find_pairs(nums, k):
    seen = set()
    pairs = set()
    for num in nums:
        complement = k - num
        if complement in seen:
            pairs.add(tuple(sorted((num, complement))))
        seen.add(num)
    return list(pairs)
nums = [1, 5, 7, -1, 5, 3, 4, 2, 8]
k = 6
print(find_pairs(nums, k))
