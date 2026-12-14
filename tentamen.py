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
    teller = 0
    nieuwestr= ""
    grootste = 0
    klinker = "AEIOUaieou"
    for word in words:
        for i in word:
            if i in klinker:
                teller += 1
        
        if teller > grootste:
            grootste = teller
            nieuwestr += word
            
            
    return nieuwestr
        