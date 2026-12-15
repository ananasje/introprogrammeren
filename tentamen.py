def most_vowely_word(words: list[str]) -> str:
    """
    >>> most_vowely_word(["appel", "banaan", "peer"])
    'banaan'
    >>> most_vowely_word(["auto", "idee", "boot"])
    'idee'
    >>> most_vowely_word(["kat", "hond"])
    'hond'
    >>> most_vowely_word([])
    ''
    """
    
    nieuwestr = ""
    grootste = 0
    klinker = "AEIOUaieou"
    for word in words:
        teller = 0
        
        for teken in word:
            if teken in klinker:
                teller += 1
        
        if teller >= grootste:
            grootste = teller
            nieuwestr += word
            nieuwestr = ""
            
            
    return nieuwestr
        