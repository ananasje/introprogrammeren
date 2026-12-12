def vowel_counts(words: list[str]) -> list[int]:
    """
    >>> vowel_counts(["kat", "boom", "vis"])
    [1, 2, 1]

    >>> vowel_counts(["hallo", "wereld"])
    [2, 2]

    >>> vowel_counts(["", "xyz"])
    [0, 0]

    >>> vowel_counts([])
    []
    """
    nieuwelst = []
    klinkers = "aeiouAEIOU"
    for word in words:
        teller = 0
        for teken in word:
            if teken in klinkers:
                teller += 1
                
        nieuwelst.append(teller)
    
    return nieuwelst