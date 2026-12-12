def column_sums(rows: list[list[int]]) -> list[int]:
    """
    >>> column_sums([[2, 4, 6], [1, 3], [5]])
    [8, 7, 6]
    >>> column_sums([[1, 2], [3, 4]])
    [4, 6]
    >>> column_sums([[10], [2, 8, 4], [], [1, 1]])
    [13, 9, 4]
    >>> column_sums([])
    []
    >>> column_sums([[], []])
    []
    """
    langste = 0
    totaal = 0
    nieuwelst = []
    for nums in rows:
        if len(nums) > langste:
            langste = len(nums)
    
    for i in range(langste):
        for nums in rows:
            if i < len(nums):
                totaal += nums[i]
        nieuwelst.append(totaal)
        totaal = 0
    
    return nieuwelst
        
    
    