def chunk(nums: list[int], size: int) -> list[list[int]]:
    """
    >>> chunk([1, 2, 3, 4, 5, 6], 2)
    [[1, 2], [3, 4], [5, 6]]
    """
    
    for i in range(len(nums)):
        if i < size: