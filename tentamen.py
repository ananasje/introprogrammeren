def rotate_left(nums: list[int]) -> list[int]:
    """
    >>> rotate_left([1, 2, 3, 4])
    [2, 3, 4, 1]
    >>> rotate_left([8, 9])
    [9, 8]
    >>> rotate_left([5])
    [5]
    >>> rotate_left([])
    []
    """
    nieuwelst = []
    
    for i in range(1, len(nums)):
        nieuwelst.append(nums[i])
        
        if len(nums) > 0:
            nieuwelst.append(nums[0])
    return nieuwelst