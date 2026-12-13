def is_sorted(nums: list[int]) -> bool:
    """
    >>> is_sorted([1, 2, 3, 4])
    True
    >>> is_sorted([1, 3, 2, 4])
    False
    >>> is_sorted([5, 5, 5])
    True
    >>> is_sorted([])
    True
    >>> is_sorted([7])
    True
    """
    
    for i in range(len(nums) - 1):
        if nums[i] > nums[i +1]:
            return False
    
    return True