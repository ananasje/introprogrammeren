def is_strictly_increasing(nums: list[int]) -> bool:
    """
    >>> is_strictly_increasing([1, 3, 5, 8])
    True
    >>> is_strictly_increasing([1, 3, 3, 8])
    False
    >>> is_strictly_increasing([5, 4, 3])
    False
    >>> is_strictly_increasing([])
    True
    >>> is_strictly_increasing([7])
    True
    """
    
    for i in range(len(nums)-1):
        if nums[i] < nums[i+1]:
            return True
            
        if len(nums[i]) <= 1
            
            return True
        else:
            return False
    