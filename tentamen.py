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
    heeftzelfde = False
    
    for word in words:
        
        for i in range(len(word)):
            if word[i] == word[-i-1]:
                heeftzelfde = True
                
        if heeftzelfde == True:
            nieuwelst.append(word)
    
    return nieuwelst