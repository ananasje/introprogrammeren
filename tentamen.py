def rotate(nums: list[int]) -> list[int]:
    """
    >>> rotate([1, 2, 3, 4])
    [4, 1, 2, 3]

    >>> rotate([5, 6, 7])
    [7, 5, 6]

    >>> rotate([1])
    [1]

    >>> rotate([])
    []
    """
    
    nieuwelst = []
    nieuwelst.append(nums[-1])
    
    for i in range (len(nums) -1):
        
        if i == (len(nums) -1):
            nieuwelst.append(nums[i])
        else:
            nieuwelst.append(nums[i])
            
    return nieuwelst