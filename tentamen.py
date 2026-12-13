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
    
    if len(a) < len(b):
        grens = len(a)
    
    else:
        grens = len(b)
    
    for i in range(grens):
        nieuwelst.append(a[i])
        nieuwelst.append(b[i])
        
    for i in range(grens, len(a)):
        nieuwelst.append(a[i])

    for i in range(grens, len(b)):
        nieuwelst.append(b[i])
    
    return nieuwelst
    if len(a) < len(b):
        grens = len(a)
    
    else:
        grens = len(b)
    
    for i in range(grens):
        nieuwelst.append(a[i])
        nieuwelst.append(b[i])
        
    for i in range(grens, len(a)):
        nieuwelst.append(a[i])

    for i in range(grens, len(b)):
        nieuwelst.append(b[i])
    
    return nieuwelst
    