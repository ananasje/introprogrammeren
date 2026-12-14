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
    if len(nums) < 1:
        return -1
    grootsteindex = 0
    grootste = nums[0]
        
    if len(nums) < 1:
        return -1
        
    for i in range(len(nums)):
        if nums[i] > grootste:
            grootsteindex = i
            grootste = nums[i]
            
            
    return grootsteindex