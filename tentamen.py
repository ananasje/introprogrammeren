def zip_from_end(strs: list[str]) -> str:
    """
    >>> zip_from_end(["abc", "de", "f"])
    'cefbda'
    >>> zip_from_end(["abcd", "xy"])
    'dycxba'
    >>> zip_from_end(["", "abc", "x"])
    'cxba'
    >>> zip_from_end([])
    ''
    """
    grootste = 0
    nieuwestr = ""
    for woord in strs:
        if len(woord) > grootste:
            grootste = len(woord)
    
    for i in range(grootste):
        
        for word in strs:
            if len(word) > grootste:
                nieuwestr += word[-1-i]
    
    return nieuwestr