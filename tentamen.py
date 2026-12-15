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
    if len(words) < 1:
        return words
    
    
    for word in words:
        if len(word) < 1:
            if word[0] == word[-1]:
                nieuwelst.append(word)
    
    return nieuwelst