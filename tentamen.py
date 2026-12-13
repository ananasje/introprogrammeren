def merge_sorted(a: list[int], b: list[int]) -> list[int]:
    """
    >>> merge_sorted([1, 4, 7], [2, 3, 8])
    [1, 2, 3, 4, 7, 8]
    >>> merge_sorted([1, 2, 2], [2, 2, 3])
    [1, 2, 2, 2, 2, 3]
    >>> merge_sorted([], [3, 5])
    [3, 5]
    >>> merge_sorted([1, 3, 5], [])
    [1, 3, 5]
    """
    nieuwelst = []
    for i in range(len(a)):
        if a[i] < b[j]:
            nieuwelst.append(a[i])
    for j in range(len(b)):
            
            if a[i] < b[j]:
                nieuwelst.append(a[i])
            else:
                nieuwelst.append(b[j])
    
    return nieuwelst