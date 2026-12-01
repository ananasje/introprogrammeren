def first_peak(nums: list[int]) -> int:
    """
    >>> first_peak([1, 5, 2, 7, 3])
    1
    >>> first_peak([1, 2, 3, 4])
    -1
    >>> first_peak([5, 2, 5, 1])
    2
    >>> first_peak([])
    -1
    """
    teller = 0
    for i in range(1,len(s)):
        if s[i] > s[i + 1] and s[i] > s[i - 1]:
            return i
          
    