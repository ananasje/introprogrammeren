def has_duplicate(nums: list[int]) -> bool:
    """
    >>> has_duplicate([3, 7, 2, 7])
    True
    >>> has_duplicate([1, 2, 3, 4])
    False
    >>> has_duplicate([5, 5])
    True
    >>> has_duplicate([])
    False
    """
    zakje = []
    teller = 0
    i = 0
    j = i
    for num1 in nums:
        for num2 in (num1, len(nums))