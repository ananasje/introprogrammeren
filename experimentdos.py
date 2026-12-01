def count_target_pairs(nums: list[int], target: int) -> int:
    """
    >>> count_target_pairs([1, 2, 3, 4], 5)
    2
    >>> count_target_pairs([2, 2, 2], 4)
    3
    >>> count_target_pairs([1, 2, 3], 10)
    0
    >>> count_target_pairs([], 5)
    0
    """
    teller = 0
    
    for i in range(len(nums)):
        for j in range(i + 1,(len(nums))):
            if nums[i] + nums[j] == target:
                teller += 1
                
    return teller