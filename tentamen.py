def remove_suffix(s: str, suffix: str) -> str:
    """
    >>> remove_suffix("walking", "ing")
    'walk'
    >>> remove_suffix("banana", "ban")
    'banana'
    >>> remove_suffix("hello", "hello")
    ''
    >>> remove_suffix("python", "")
    'python'
    """
    
    nieuwstr = ""
    heeftsuffix = True
    start = len(s) - len(suffix)
    if len(suffix) < len(s):
        for i in range(len(suffix)):
            if s[start + i] != suffix[i]:
                heeftsuffix = False
            
    if heeftsuffix == False:
        return s
        
    for i in range(start):
        if heeftsuffix == True:
            nieuwstr += s[i]
            
    return nieuwstr