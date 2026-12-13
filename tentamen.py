def common_elements(a: list[int], b: list[int]) -> list[int]:
    """
    >>> common_elements([1, 3, 5, 8], [2, 3, 5, 7, 8])
    [3, 5, 8]

    >>> common_elements([1, 2, 4], [3, 5, 6])
    []

    >>> common_elements([], [1, 2])
    []

    >>> common_elements([2, 4, 6], [2, 4, 6])
    [2, 4, 6]
    """
    nieuwelst = []
    for i in range(len(a)):
        for j in range(i + 1, len(b)):
            if a[i] == b[j]:
                if a[i] not in nieuwelst:
                    nieuwelst.append(a[i])
    return nieuwelst
    
    