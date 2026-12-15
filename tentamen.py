def count_until_limit(nums: list[int], limit: int) -> int:
    """
    >>> count_until_limit([3, 4, 5, 2], 10)
    2
    >>> count_until_limit([2, 3, 5], 10)
    3
    >>> count_until_limit([8, 1, 2], 5)
    0
    >>> count_until_limit([1, 2, 3, 4], 6)
    3
    >>> count_until_limit([], 10)
    0
    """
    i = 0
    totaal = 0
    teller = 0
    while i < len(nums) and totaal <= limit:
        totaal += nums[i]
        
        if totaal <= limit:
            teller += 1
        
        i += 1
    
    return teller