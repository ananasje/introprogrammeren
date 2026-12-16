def matching_end_count(a: str, b: str) -> int:
    """
    >>> matching_end_count("abc", "axc")
    2
    >>> matching_end_count("kat", "bat")
    2
    >>> matching_end_count("abcde", "xce")
    1
    >>> matching_end_count("", "abc")
    0
    """
    i = 0
    j = 0
    teller = 0
    
    while i < len(a) and j < len(b):
        if a[-1 -i] == b[-1 -j]:
            teller += 1
        i += 1
        j += 1
        
    return teller