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
    grens = 0
    if len(a) < len(b):
        grens = len(a)
        
    if len(a) > len(b):
        grens = len(b)     
    
    while i < len(a) and j < len(b):
        if a[i]
        
                
                
                