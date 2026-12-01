def count_equal_pairs(nums: list[int]) -> int:
    """
    >>> count_equal_pairs([1, 1, 2, 2])
    2
    """
    teller = 0
    
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):