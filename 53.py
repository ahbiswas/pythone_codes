def rotate_list_blocks(nums, k):
    result = []
    for i in range(0, len(nums), k):
        block = nums[i:i+k]
        result.extend(block[::-1])
    return result
nums = [1, 2, 3, 4, 5, 6, 7, 8]
k = 3
rotated = rotate_list_blocks(nums, k)
print(rotated)
