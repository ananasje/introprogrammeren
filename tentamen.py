def longest_equal_run(nums: list[int]) -> int:
    """
    >>> longest_equal_run([1, 1, 2, 2, 2, 3])
    3
    >>> longest_equal_run([4, 4, 4, 2, 2])
    3
    >>> longest_equal_run([1, 2, 3])
    1
    >>> longest_equal_run([7, 7, 7])
    3
    >>> longest_equal_run([8])
    1
    >>> longest_equal_run([])
    0
    """
    teller = 1
    langsteteller = 0
    if len(nums) <= 0:
        return 0
    if len(nums) == 1:
        return 1
    for i in range(len(nums)-1):
        if nums[i] == nums[i +1]:
             teller += 1
        else:
            if teller >= langsteteller:
                langsteteller = teller
                teller = 1
        if teller > langsteteller:
            langsteteller = teller
    
    return langsteteller
                