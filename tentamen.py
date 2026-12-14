def move_smallest_to_front(nums: list[int]) -> list[int]:
    """
    >>> move_smallest_to_front([7, 5, 9, 2])
    [2, 5, 9, 7]
    >>> move_smallest_to_front([8, 1, 5, 9])
    [1, 8, 5, 9]
    >>> move_smallest_to_front([4, 3, 2])
    [2, 3, 4]
    >>> move_smallest_to_front([6])
    [6]
    """
    
    kleinsteindex = 0
    
    kleinste = nums[0]
    for i in range(len(nums)):
        if nums[i] < kleinste:
            kleinsteindex = i
            kleinste = nums[i]
    
    return kleinsteindex