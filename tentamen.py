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
        zakje.append(nums[i])
            
        if len(zakje) == size :
            nieuwelst.append(zakje)
            zakje = []
    if len(zakje) != 0:
        nieuwelst.append(zakje)
            
    return nieuwelst
        
