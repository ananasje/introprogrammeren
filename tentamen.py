def collect_ends(words: list[str]) -> str:
    """
    >>> collect_ends(["kat", "boom", "vis"])
    'kbvtms'
    >>> collect_ends(["abc", "", "de"])
    'adce'
    >>> collect_ends(["a", "b"])
    'abab'
    >>> collect_ends([""])
    ''
    >>> collect_ends([])
    ''
    """
    nieuwestr = ""
    grootste = 0
    for word in words:
        if len(word) > grootste:
            grootste = len(word)
            
    for i in range (grootste):
        for word in words:
            nieuwestr += word[0]
             nieuwestr += word[-1]
            
    
    return nieuwestr
                
                