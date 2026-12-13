def interleave(a: list[int], b: list[int]) -> list[int]:
    """
    >>> interleave([1, 3, 5], [2, 4, 6])
    [1, 2, 3, 4, 5, 6]

    >>> interleave([1, 2], [10, 20, 30, 40])
    [1, 10, 2, 20, 30, 40]

    >>> interleave([], [1, 2])
    [1, 2]

    >>> interleave([1, 2, 3], [])
    [1, 2, 3]

    >>> interleave([], [])
    []
    """
    
    nieuwelst = []
    for i in a and j in b:
            nieuwelst.append(i)
            nieuwelst.append(j)
    
    return nieuwelst
    
    