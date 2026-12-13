def smallest_index(nums: list[int]) -> int:
    """
    >>> smallest_index([4, 2, 5, 1])
    3
    >>> smallest_index([9, 3, 7, 8])
    1
    >>> smallest_index([2, 5, 2])
    0
    >>> smallest_index([])
    -1
    """
    kleinstegetal = 0
    tussenstop = 0
    for i in range(len(nums) -1):
        if nums[i] < nums[i + 1]:
            tussenstop += i
            
        if tussenstop < kleinstegetal:
            kleinstegetal = tussenstop
            tussenstop = 0
        
    return kleinstegetal
    
    