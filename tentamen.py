def interleave_filtered(s1: str, s2: str) -> str:
    """
    >>> interleave_filtered("abc", "XYZ")
    'aXbYcZ'
    >>> interleave_filtered("a2bc", "WXYZ")
    'aWbYcZ'
    >>> interleave_filtered("abcde", "XY")
    'aXbY'
    >>> interleave_filtered("1a3", "XbZ")
    'ab'
    >>> interleave_filtered("", "abc")
    ''
    """
    nieuwestr = ""
    for i in range(min(len(s1), len(s2))):
        if s1[i].isalpha() and s2[i].isalpha():
            nieuwestr += s1[i]
            nieuwestr += s2[i]
    
    return nieuwestr
    
    
    