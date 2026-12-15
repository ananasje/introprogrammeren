def column_strings(strs: list[str]) -> list[str]:
    """
    >>> column_strings(["abc", "de", "f"])
    ['adf', 'be', 'c']
    >>> column_strings(["abcd", "xy"])
    ['ax', 'by', 'c', 'd']
    >>> column_strings(["", "ab", ""])
    ['a', 'b']
    >>> column_strings([])
    []
    """
    
    nieuwestr = ""
    nieuwelst = []
    grootste =  0
    for word in strs:
        if len(word) > grootste:
            grootste = len(word)
    for i in range(grootste):
        for word in strs:
            if i < len(word):
                nieuwestr += word[i]
            
        nieuwelst.append(nieuwestr)
        nieuwestr = ""
        
    return nieuwelst
    
    
    
    