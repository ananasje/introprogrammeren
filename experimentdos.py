def count_increases(nums: list[int]) -> int:
    """
    >>> count_increases([2, 5, 3, 7, 9])
    3
    >>> count_increases([5, 4, 3, 2])
    0
    >>> count_increases([1, 1, 2, 2, 3])
    2
    >>> count_increases([])
    0
    """
    teller = 0
    for i in range(1,(len(nums))):
        if i[nums - 1] < i[nums]:
            teller += 1
    
    return teller