def matching_positions(a: str, b: str) -> list[int]:
    """
    >>> matching_positions("abcde", "axc")
    [0, 2]
    >>> matching_positions("kat", "kater")
    [0, 1, 2]
    >>> matching_positions("abc", "xyz")
    []
    >>> matching_positions("aaa", "aaa")
    [0, 1, 2]
    >>> matching_positions("", "abc")
    []
    """
    i = 0
    j = 0
    nieuwlst = []
    if len(a) < len(b):
        grens = len(a)
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            nieuwlst.append[i]
        i += 1
        j += 1
        
    return nieuwlst
                
                
                