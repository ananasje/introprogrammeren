def selection_sort(nums: list[int]) -> list[int]:
    """
    >>> selection_sort([7, 9, 5, 2])
    [2, 5, 7, 9]
    >>> selection_sort([5, 3, 5, 1])
    [1, 3, 5, 5]
    >>> selection_sort([-2, 8, -5, 0])
    [-5, -2, 0, 8]
    >>> selection_sort([])
    []
    """
    
    for i in range(len(nums)):
        kleinste = nums[i]
        kleinsteindex = i
        for j in range(i + 1, len(nums)):
            if nums[j] < kleinste:
                kleinste = nums[j]
                kleinsteindex = j
                
        nums[i] , nums[kleinsteindex] = nums[kleinsteindex], nums[i]
    
    return nums