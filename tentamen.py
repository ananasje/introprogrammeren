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
    for i in range(len(a)):
        for j in range(i + 1, len(b)):
            if a[i] < b[j]:
                nieuwelst.append(a[i])
            
            else:
                nieuwelst.append(b[j])
    
    return nieuwelst
    
    