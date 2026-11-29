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
    totaal = 0
    for i in range (len(nums)):
        if i != 0:
            totaal += (nums[i] + nums[i-1])
            newlst.append(totaal)
        else:
            newlst.append(nums[i])
    
    return newlst