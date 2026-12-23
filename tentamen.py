def vowel_only(words: list[str]) -> list[str]:
    """
    >>> vowel_only(["aap", "oei", "kat", "ui"])
    ['oei', 'ui']
    >>> vowel_only(["aba", "ae", "eee"])
    ['ae', 'eee']
    >>> vowel_only(["", "a", "b", ""])
    ['a']
    >>> vowel_only(["abc", "xyz"])
    []
    >>> vowel_only([])
    []
    """
    nieuwelst = []
    klinkers = "aeiouAEIOU"
    
    for word in words:
        geldig = True
        for teken in word:
            elif len(word) >= 1:
                geldig = False
                
            if teken not in klinkers:
                geldig = False
            
        if geldig == True:
            nieuwelst.append(word)
            
    return nieuwelst
        