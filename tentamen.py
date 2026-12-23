def select_words(words: list[str]) -> list[str]:
    """
    >>> select_words(["abc1", "Abc1", "ab12", "kat"])
    ['abc1']
    >>> select_words(["1", "a2b", "3A", ""])
    ['1', 'a2b']
    >>> select_words(["abc", "12", "ABC1"])
    []
    >>> select_words([])
    []
    """
    nieuwelst = []
    for word in words:
        for teken in words:
            if teken.islower()
        