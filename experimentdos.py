def count_shared_letters(first: str, second: str) -> int:
    """
    >>> count_shared_letters("aba", "aa")
    4
    >>> count_shared_letters("ab", "ba")
    2
    >>> count_shared_letters("abc", "xyz")
    0
    >>> count_shared_letters("", "hello")
    0
    """
    
    teller = 0
    for i in first:
        for j in second:
            if first[i] == first[j]:
                teller += 1
    
    return teller
    