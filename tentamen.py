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
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        
        if a[i] < b[j]:
            nieuwelst.append(a[i])
            i += 1
        else:
            nieuwelst.append(b[j])
            j += 1
    while i < len(a):
        nieuwelst.append(a[i])
        i += 1

    while j < len(b):
        nieuwelst.append(b[j])
        j += 1
    return nieuwelst