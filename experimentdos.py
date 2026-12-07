def remove_duplicates(s: str) -> str:
    """
    >>> remove_duplicates("aaabbcca")
    'abca'
    >>> remove_duplicates("aabaca")
    'abaca'
    >>> remove_duplicates("aaaa")
    'a'
    >>> remove_duplicates("")
    ''
    """
    nieuwestr = ""
    for i in range(len(s)- 1):
        if s[i] != s[i + 1]:
            
            nieuwestr += s[i]
            
    if s[i] != s[i + 1]:
        nieuwestr += s[i]
        
    return nieuwestr