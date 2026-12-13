def merge_descending(a: list[int], b: list[int]) -> list[int]:
    """
    >>> merge_descending([1, 4, 7], [2, 3, 8])
    [8, 7, 4, 3, 2, 1]

    >>> merge_descending([1, 3, 5], [2, 4, 6])
    [6, 5, 4, 3, 2, 1]

    >>> merge_descending([], [2, 4])
    [4, 2]

    >>> merge_descending([5, 5], [5, 6])
    [6, 5, 5, 5]
    """
    i = len(a) - 1
    j = len(b) - 1
    nieuwelst = []
    while i >= 0 and j >= 0:
        if a[i] > b[j]:
            nieuwelst.append(a[i])
            i -= 1
        else:
            nieuwelst.append(b[j])
            j -= 1
    while i >= 0:
        nieuwelst.append(a[i])
        i -= 1
    while j >= 0:
        nieuwelst.append(b[j]) 
        j -= 1
    return nieuwelst