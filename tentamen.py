def largest_index(nums: list[int]) -> int:
    """
    >>> largest_index([4, 9, 2, 7])
    1
    >>> largest_index([-8, -2, -5])
    1
    >>> largest_index([7, 3, 7])
    0
    >>> largest_index([])
    -1
    """
    grootste = 0
    
    for i in range(len(nums)):
        grootste = 0
        for j in range(i+1, len(nums)):
            if nums[i] < nums[j]:
                grootste = j
    
    return grootste