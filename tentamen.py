def select_mixed_case(words: list[str]) -> list[object]:
    """
    >>> select_mixed_case(["Hallo", "HELLO", "kat", "PyThOn"])
    [['Hallo', 'PyThOn'], 2]
    >>> select_mixed_case(["A1b", "123", ""])
    [['A1b'], 2]
    >>> select_mixed_case(["ABC", "abc"])
    [[], 2]
    >>> select_mixed_case([])
    [[], 0]
    """
    hoofdteller = 0
    kteller = 0
    gteller = 0
    nieuwelst = []
    for word in words:
        for teken in words:
            if teken.isupper():
                kteller += 1
            elif teken.islower():
                gteller += 1
        if kteller >= 1 and gteller >=1:
            nieuwelst.append(word)
            kteller = 0
            gteller = 0
        else:
            hoofdteller += 1
            
    return nieuwelst, hoofdteller
            