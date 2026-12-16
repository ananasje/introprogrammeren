def remove_repeated_suffix(s: str, suffix: str) -> str:
    """
    >>> remove_repeated_suffix("test!!", "!")
    'test'
    >>> remove_repeated_suffix("abcabc", "abc")
    ''
    >>> remove_repeated_suffix("banana", "na")
    'ba'
    >>> remove_repeated_suffix("python", "")
    'python'
    >>> remove_repeated_suffix("kat", "hond")
    'kat'
    """
    
    if len(suffix) > len(s):
        return s
    if len(suffix) <= 0:
        return s
        
    grens = len(s) - len(suffix)
    heeftsuffix = True
    nieuwestr = ""
    
    for i in range (len(suffix)):
        if s[grens + i] != suffix[i]:
            heeftsuffix = False
        heeftsuffix True
    if heeftsuffix == True:
        for i in range(len(s),grens):
            nieuwestr += s[i]
    
    return nieuwestr