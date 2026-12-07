def has_duplicate(nums: list[int]) -> bool:
    """
    >>> has_duplicate([3, 7, 2, 7])
    True
    >>> has_duplicate([1, 2, 3, 4])
    False
    >>> has_duplicate([5, 5])
    True
    >>> has_duplicate([])
    False
    """
    zakje = []
    teller = 0
    for num in nums:
        if num in zakje:
            teller += 1
        else:
            zakje.append(num)
    
    if teller != 0:
        return True
    else:
        return False