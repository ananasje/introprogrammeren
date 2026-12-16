def special_sort(nums: list[int]) -> list[int]:
    """
    >>> special_sort([7, 9, 5, 2])
    [2, 5, 7, 9]
    >>> special_sort([5, 3, 5, 1])
    [1, 3, 5, 5]
    >>> special_sort([-2, 8, -5, 0])
    [-5, -2, 0, 8]
    >>> special_sort([])
    []
    """
    for i in range(len(nums)):
        for j in range(i +1, len(nums)):
            if nums[i] > nums[j]:
                nums[i], nums[j] = nums[j], nums[i]
    
    return nums