def smallest_index(nums: list[int]) -> int:
    """
    >>> smallest_index([4, 2, 5, 1])
    3
    >>> smallest_index([9, 3, 7, 8])
    1
    >>> smallest_index([2, 5, 2])
    0
    >>> smallest_index([])
    -1
    """
    kleinstegetal = 0
    tussenstop = 0
    kleinste_index = 0

    for i in range(1, len(nums)):
        if nums[i] < nums[kleinste_index]:
            kleinste_index = ...

    return kleinste_index
    
    