def merge_lists(a: list[int], b: list[int]) -> list[int]:
    """
    >>> merge_lists([1, 4, 7], [2, 3, 8])
    [1, 2, 3, 4, 7, 8]

    >>> merge_lists([1, 3, 5], [2, 4, 6])
    [1, 2, 3, 4, 5, 6]

    >>> merge_lists([], [2, 4])
    [2, 4]
    """
    
    nieuwelst = []
    i = 0
    j = 0

    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            nieuwelst.append(a[i])
            i += 1
        elif b[j] < a[i]:
            nieuwelst.append(b[j])
            j += 1
    while i < len(a):
        nieuwelst.append(a[i])
    i += 1

    while j < len(b):
        nieuwelst.append(b[j])
    j += 1
    
            
    return nieuwelst
    
    