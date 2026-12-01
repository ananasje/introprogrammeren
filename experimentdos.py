def count_equal_pairs(nums: list[int]) -> int:
    """
    >>> count_equal_pairs([1, 1, 2, 2])
    2
    """
    teller = 0
    
    for i in range(len(nums)):
        i = 0
        j = i + 1
        if s[i] =