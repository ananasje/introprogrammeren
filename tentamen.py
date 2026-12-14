def move_largest_to_end(nums: list[int]) -> list[int]:
    """
    >>> move_largest_to_end([9, 3, 5, 2])
    [2, 3, 5, 9]
    >>> move_largest_to_end([4, 8, 2, 6])
    [4, 6, 2, 8]
    >>> move_largest_to_end([1, 2, 3])
    [1, 2, 3]
    >>> move_largest_to_end([])
    []
    """
    if len(nums) < 1:
        return nums
        
    grootste = nums[0]
    grootsteindex = 0
    
    for i in range(len(nums)):
        if nums[i] > grootste:
            grootste = nums[i]
            grootsteindex = i
            
        nums[grootsteindex], nums[i] = nums[i], nums[grootsteindex]
    return nums