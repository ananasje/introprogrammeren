def running_totals(nums: list[int]) -> list[int]:
    """
    >>> running_totals([2, 3, -1, 4])
    [2, 5, 4, 8]
    >>> running_totals([1, 1, 1])
    [1, 2, 3]
    >>> running_totals([-2, 5])
    [-2, 3]
    >>> running_totals([])
    []
    """
    newlst = []
    for i in range(1, (len(nums))):
        if i != 0:
            newlst.append(nums[i] + nums[i-1])
        elif i == :
            newlst.append(nums[i])
    
    return newlst