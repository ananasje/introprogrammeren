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
        if len(word) == 0:
            geldig = False
        for teken in word:
            
                
            elif teken not in klinkers:
                geldig = False
            
        if geldig == True:
            nieuwelst.append(word)
            
    return nieuwelst
        