def first_repeat(nums: list[int]) -> int:
    """
    >>> first_repeat([2, 4, 4, 7])
    2
    >>> first_repeat([1, 2, 3])
    -1
    >>> first_repeat([5, 5, 5])
    1
    >>> first_repeat([])
    -1
    """
    i = 0
    while i < len(nums - 1):
        if nums[i] == nums [i + 1]:
            return i + 1
        
        i += 1
        
    return -1