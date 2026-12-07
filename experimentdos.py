def first_drop(nums: list[int]) -> int:
    """
    >>> first_drop([3, 7, 5, 9])
    2
    >>> first_drop([1, 2, 3, 4])
    -1
    >>> first_drop([5, 5, 4])
    2
    >>> first_drop([])
    -1
    """
    i = 0
    
    while i:
        if nums[i] > nums[i + 1]:
                return i 
                
            i += 1
            
        else:
            return -1
        