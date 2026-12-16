def select_different_ends(strs: list[str]) -> list[object]:
    """
    >>> select_different_ends(["anna", "kat", "", "A"])
    [['kat'], 3]
    >>> select_different_ends(["bluB", "d", "", "aa"])
    [['bluB'], 3]
    >>> select_different_ends([""])
    [[''], 0]
    """
    teller = 0
    nieuwelst = []
    iszelfde = False
    for word in strs:
        for teken in word:
            if teken[0] != teken[-1]:
                teller += 1
                iszelfde = False
                
        if iszelfde == True:
            nieuwelst.append(word)
    
    return [nieuwelst, teller]
        