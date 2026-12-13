def chunk(nums: list[int], size: int) -> list[list[int]]:
    """
    >>> chunk([4, 7, 1, 9, 2, 6, 8], 3)
    [[4, 7, 1], [9, 2, 6], [8]]
    >>> chunk([5, 6], 1)
    [[5], [6]]
    >>> chunk([], 2)
    []
    """
    nieuwelst = []
    zakje = []
    
    for i in range(len(nums)):
        
        if len(zakje) < size :
            zakje.append(nums[i])
            
        else:
            nieuwelst.append(zakje)
            zakje = []
            
    return nieuwelst
        
