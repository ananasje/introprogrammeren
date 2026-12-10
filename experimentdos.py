def first_above(nums: list[int], limit: int) -> int:
    """
    >>> first_above([2, 4, 9, 3], 5)
    2
    >>> first_above([8, 3, 10], 5)
    0
    >>> first_above([1, 2, 3], 5)
    -1
    >>> first_above([], 5)
    -1
    """
    i = 0
    while i < len(nums):
        if nums[i] > limit:
            return i 
            
        else:
            i += 1
    return -1
        