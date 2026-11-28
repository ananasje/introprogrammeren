def count_uppercase_groups(s: str) -> int:
    """
    >>> count_uppercase_groups("ABcDEFgH")
    3
    >>> count_uppercase_groups("aBCdeF")
    2
    >>> count_uppercase_groups("HELLO")
    1
    >>> count_uppercase_groups("")
    0
    """
    
    ingroupword = False
    for teken in s:
        if teken.isupper()
    