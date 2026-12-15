def select_matching_ends(words: list[str]) -> list[str]:
    """
    >>> select_matching_ends(["anna", "appel", "radar", "kat"])
    ['anna', 'radar']
    >>> select_matching_ends(["a", "", "abc", "aba"])
    ['a', 'aba']
    >>> select_matching_ends(["Anna", "Bob", "aa"])
    ['aa']
    >>> select_matching_ends([])
    []
    """
    
    nieuwelst = []
    heeftzelfde = True
    
    for word in words:
        
        for i in range(len(word)):
            if word[i] != word[-1-i]:
                heeftzelfde = False
                
        if heeftzelfde == True:
            nieuwelt.append(word)
    s
    return nieuwelst