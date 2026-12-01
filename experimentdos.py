def first_peak(nums: list[int]) -> int:
    """
    >>> first_peak([1, 5, 2, 7, 3])
    1
    >>> first_peak([1, 2, 3, 4])
    -1
    >>> first_peak([5, 2, 5, 1])
    2
    >>> first_peak([])
    -1
    """
    
    for i in range(1,len(nums)):
        if nums[i] > nums[i + 1] and nums[i] > nums[i - 1]:
            return i
            
        else:
            return -1
    