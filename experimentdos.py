def count_high_totals(nums: list[int], limit: int) -> int:
    """
    >>> count_high_totals([2, -3, 4, 1], 2)
    2
    >>> count_high_totals([-1, 5, -2], 2)
    1
    >>> count_high_totals([1, 1, 1], 1)
    2
    >>> count_high_totals([], 5)
    0
    """
    teller = 0
    som = 0
    for num in nums:
        som += num
        
        if som > limit:
            teller += 1
            
    return teller