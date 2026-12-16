def word_lengths(sentence: str) -> list[int]:
    """
    >>> word_lengths("ik leer python")
    [2, 4, 6]
    >>> word_lengths("  hallo   wereld  ")
    [5, 6]
    >>> word_lengths("kat")
    [3]
    >>> word_lengths("   ")
    []
    >>> word_lengths("")
    []
    """
    teller = 0
    nieuwlst = []
    
    if len(sentence) <= 0:
        return nieuwlst
        
    for teken in sentence:
        if teken != " ":
            teller += 1
        else:
            if teller > 0:
                nieuwlst.append(teller)
            teller = 0
    if teller > 0:
        nieuwlst.append(teller)
        
            
    return nieuwlst
                
                
                