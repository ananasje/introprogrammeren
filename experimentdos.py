def count_same_neighbors(s: str) -> int:
    
    """
    >>> count_same_neighbors("aabbc")
    2
    >>> count_same_neighbors("aaaa")
    3
    >>> count_same_neighbors("abc")
    0
    >>> count_same_neighbors("")
    0
    """
    teller = 0
    for i in range(1,(len(s))):
        if s[i] == s[i - 1]:
            teller += 1
    
    return teller
    