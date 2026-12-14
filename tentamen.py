def selection_sort_descending(nums: list[int]) -> list[int]:
    """
    >>> selection_sort_descending([7, 9, 5, 2])
    [9, 7, 5, 2]
    >>> selection_sort_descending([3, 8, 3, 5])
    [8, 5, 3, 3]
    >>> selection_sort_descending([-4, -1, -8, 2])
    [2, -1, -4, -8]
    >>> selection_sort_descending([])
    []
    """
    grootste = nums[0]
    grootsteindex = 0
    for i in range(len(nums)):
        grootste = nums[0]
        grootsteindex = 0
        for j in range(i+1, len(nums)):
            if nums[i] > nums[j]:
                grootse = nums[j]
                grootsteindex = j
            
            nums[i], nums[grootsteindex] = nums[grootsteindex], nums[i]
    
    return nums