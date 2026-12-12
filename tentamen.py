def vowel_counts(words: list[str]) -> list[int]:
    """
    >>> vowel_counts(["kat", "boom", "vis"])
    [1, 2, 1]

    >>> vowel_counts(["hallo", "wereld"])
    [2, 1]

    >>> vowel_counts(["", "xyz"])
    [0, 0]

    >>> vowel_counts([])
    []
    """
    nieuwelst = []
    teller = 0
    klinkers = "aeiouAEIOU"
    for word in words:
        for teken in word:
            if teken in klinkers:
                teller += 1
                
    nieuwelst.append(teller)
    teller = 0
    
    return nieuwelst