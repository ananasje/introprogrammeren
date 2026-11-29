def remove_consecutive_duplicates(s: str) -> str:
    """
    >>> remove_consecutive_duplicates("aaabbcccc")
    'abc'
    >>> remove_consecutive_duplicates("aabbbaa")
    'aba'
    >>> remove_consecutive_duplicates("Python")
    'Python'
    >>> remove_consecutive_duplicates("")
    ''
    """
    nieuwestr = ""
    
    for i in range(1,(len(s))-1):
        
        if s[i] != s[i - 1]:
            nieuwestr += s[i]
    
    return nieuwestr