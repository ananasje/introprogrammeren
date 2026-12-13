def interleave(a: list[int], b: list[int]) -> list[int]:
    """
    >>> interleave([10, 30, 50], [20, 40])
    [10, 20, 30, 40, 50]

    >>> interleave([1], [7, 8, 9])
    [1, 7, 8, 9]

    >>> interleave([1, 2], [3, 4])
    [1, 3, 2, 4]

    >>> interleave([], [])
    []
    """
    nieuwelst = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        nieuwelst.append(a[i])
        nieuwelst.append(b[j])
        i += 1
        j += 1
    while i < len(a):
        nieuwelst.append(a[i])
        i += 1
    while j < len(b):
        nieuwelst.append(b[j])
        j += 1
    return nieuwelst
    
    