def vowely_words(words: list[str]) -> list[str]:
    """
    >>> vowely_words(["boom", "tak", "auto", "fiets", "muur"])
    ['boom', 'auto', 'fiets', 'muur']
    >>> vowely_words(["Aap", "Noot", "Mies"])
    ['Aap', 'Noot', 'Mies']
    >>> vowely_words(["krk", "blb", "plop"])
    []
    >>> vowely_words([])
    []
    """
    klinkers = "aeiouAEIOU"
    
    for word in words:
        teller = 0
        for teken in word:
            if teken in klinkers:
                