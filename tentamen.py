def find_smallest_index(nums: list[int]) -> int:
    """
    >>> find_smallest_index([7, 5, 9, 2])
    3
    >>> find_smallest_index([8, 1, 5, 9])
    1
    >>> find_smallest_index([-4, -8, 3])
    1
    >>> find_smallest_index([6])
    0
    """
    
    kleinsteindex = 0
    
    kleinste = nums[0]
    for i in range(len(nums)):
        if nums[i] < kleinste:
            kleinsteindex = i
            kleinste = nums[i]
    
    return kleinsteindex