def even_running_totals(nums: list[int]) -> list[int]:
    """
    >>> even_running_totals([2, 3, -1, 4])
    [2, 4, 8]
    >>> even_running_totals([1, 1, 1])
    [2]
    >>> even_running_totals([-2, 5])
    [-2]
    >>> even_running_totals([])
    []
    """
   teller = 0
    hoogsteteller = 0
    for i in range(1,(len(nums))):
        if nums[i] % 2 == 0:
            newlist.append(nums[i])
            teller += 1
        else:
            if teller > hoogsteteller:  
    newlist = []
   
                