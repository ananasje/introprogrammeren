def is_sorted(nums: list[int]) -> bool:
    """
    >>> is_sorted([1, 2, 3, 4])
    True
    >>> is_sorted([1, 3, 2, 4])
    False
    >>> is_sorted([5, 5, 5])
    True
    >>> is_sorted([])
    True
    >>> is_sorted([7])
    True
    """
    
    for i in range(-1, (len(nums))):
        if len(nums) == 1 :
            return True
        if len(nums) == 0 :
            return True
            
        if nums[i + 1] == (nums[i] +1):
            return True
        
        if nums[i] == nums[i+1]:
            return True
            
        
        else:
            return False