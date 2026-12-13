def chunk(nums: list[int], size: int) -> list[list[int]]:
    """
    >>> chunk([1, 2, 3, 4, 5, 6], 2)
    [[1, 2], [3, 4], [5, 6]]
    >>> chunk([1, 2, 3, 4, 5], 2)
    [[1, 2], [3, 4], [5]]
    >>> chunk([], 2)
    []
    """
    groep = []
    lijst = []
    for num in nums:
        groep.append(num)
        
        if len(groep) == size:
            lijst.append(groep)
            
        if len(groep) > size:
            groep = []
            
    if len(groep) < size:   
        lijst.append(groep)
        
    return lijst