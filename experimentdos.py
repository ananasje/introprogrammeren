def replace_negatives(nums: list[int]) -> list[int]:
    """
    >>> replace_negatives([3, -2, 5, -7, 0])
    [3, 0, 5, 0, 0]

    >>> replace_negatives([-1, -4, -9])
    [0, 0, 0]

    >>> replace_negatives([1, 2, 3])
    [1, 2, 3]

    >>> replace_negatives([])
    []
    """
    newlist = []
    for teken in nums:
        if teken < 0:
            newlist.append(0)
        else:
            newlist.append(teken)
            
    return newlist