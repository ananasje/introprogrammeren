def select_palindromes(strs: list[str]) -> list[str]:
    """
    >>> select_palindromes(["lepel", "spoon", "ada", "Raar"])
    ['lepel', 'ada']
    >>> select_palindromes(["naruto", "hxh", "bleach"])
    ['hxh']
    >>> select_palindromes([""])
    ['']
    >>> select_palindromes(["abba", "ABBA", " AbBa"])
    ['abba', 'ABBA']
    """
    nieuwlst = []
    ispalindroom = False
    for word in strs:
        ispalindroom = False
        for i in range(len(word)):
            if word[i] == word[-1 - i]:
                ispalindroom = True
                
    if ispalindroom == True:
        nieuwlst.append(word)
    
    return nieuwlst