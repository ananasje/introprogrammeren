def longest_increasing_run(nums: list[int]) -> int:
    """
    >>> longest_increasing_run([1, 3, 5, 2, 4])
    3
    >>> longest_increasing_run([5, 4, 3, 2])
    1
    >>> longest_increasing_run([1, 1, 2, 3, 4])
    4
    >>> longest_increasing_run([7])
    1
    >>> longest_increasing_run([])
    0
    """
    
    teller = 1
    langste = 0
    if len(nums) < 1:
        return 0
        
    for i in range(len(nums)-1):
        if nums[i] < nums[i + 1]:
            teller += 1
        else:
            if teller > langste:
                langste = teller
            teller = 1
    if teller > langste:
        langste = teller
        
    return langste
                
                
                
                