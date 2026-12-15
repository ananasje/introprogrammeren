def interleave_strings(a: str, b: str) -> str:
    """
    >>> interleave_strings("abc", "XYZ12")
    'aXbYcZ12'
    >>> interleave_strings("hello", "AB")
    'hAeBllo'
    >>> interleave_strings("", "abc")
    'abc'
    >>> interleave_strings("123", "abc")
    '1a2b3c'
    """
    i = 0
    j = 0
    
    nieuwestr = ""
    while i < len(a) and j < len(b):
        if i < j:
            nieuwestr += a[i]