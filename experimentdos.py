def filter_numbers(nums: list[int], limit: int) -> list[int]:
    """
    >>> filter_numbers([3, 8, 1, 10, 5], 5)
    [8, 10]
    >>> filter_numbers([-3, 0, 4, -1], -2)
    [0, 4, -1]
    >>> filter_numbers([2, 2, 2], 2)
    []
    >>> filter_numbers([], 5)
    []
    """
    newlst = []
    
    for num in nums:
        if teken > limit:
            newlst.append(teken)
            
    return newlst
    
                