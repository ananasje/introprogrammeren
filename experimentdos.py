def has_duplicate(nums: list[int]) -> bool:
    """
    >>> has_duplicate([3, 7, 2, 7])
    True
    >>> has_duplicate([1, 2, 3, 4])
    False
    >>> has_duplicate([5, 5])
    True
    >>> has_duplicate([])
    False
    """
    
    teller = 0
    i = 0
    j = i +1
    for i in range (len(nums)):
        for j in (i + 1, len(nums)):
            if nums[i] == nums[j]:
                return True
    
    return False