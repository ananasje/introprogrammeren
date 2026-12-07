def select_double_letters(words: list[str]) -> list[str]:
    """
    >>> select_double_letters(["appel", "kat", "boom", "vis"])
    ['appel', 'boom']
    >>> select_double_letters(["aa", "abc", "missie"])
    ['aa', 'missie']
    >>> select_double_letters(["fiets", "stoel"])
    []
    >>> select_double_letters([])
    []
    """
    newlist = []
    
    for word in words:
        dubbel = False
        for i in range ((len(word) -1)):
            if word[i] == word[i + 1]:
                newlist.append(word)
                dubbel = True
                
        if dubbel:
          newlist.append(word)  
    return newlist
                