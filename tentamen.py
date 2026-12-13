def find_smallest(nums: list[int]) -> int:
    """
    >>> find_smallest([7, 5, 2, 9])
    2
    >>> find_smallest([8, 3, 5, 1])
    1
    >>> find_smallest([-4, -8, 3])
    -8
    >>> find_smallest([6])
    6
    """
    kleinste = nums[0]
    
    for i in range (len(nums)):
        if nums[i] < kleinste:
            kleinste = nums[i]
        
        return kleinste