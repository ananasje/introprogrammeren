def sum_before_negative(nums: list[int]) -> int:
    """
    >>> sum_before_negative([3, 5, 2, -4, 10])
    10
    >>> sum_before_negative([1, 2, 3])
    6
    >>> sum_before_negative([-2, 4, 8])
    0
    >>> sum_before_negative([])
    0
    """
    totaal = 0
    i = 0
    while i < len(nums) and nums[i] >= 0:
        
        i + 1
        totaal += nums[i]
    
    return totaal
                