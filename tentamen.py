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
    for i in range(len(start), len(s)):
        if s[i] != suffix[i]:
            heeftsuffix = False
    for i in range(len(start)):
        if heeftsuffix == True:
            nieuwstr += s[i]
            
    return nieuwstr