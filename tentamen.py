def shortest_vowely_word(words: list[str]) -> str:
    """
    >>> shortest_vowely_word(["appel", "ei", "boom", "kat"])
    'ei'
    >>> shortest_vowely_word(["peer", "boot", "kaas"])
    'peer'
    >>> shortest_vowely_word(["kat", "hond", "fiets"])
    'fiets'
    >>> shortest_vowely_word(["kat", "hond"])
    ''
    >>> shortest_vowely_word([])
    ''
    """
    klinkers = "aeiouAEIOU"
    teller = 0
    nieuwestr = ""
    for word in words:
        for teken in word:
            if teken in klinkers:
                teller += 1
                
        if teller >= 2:
            if nieuwestr == "" or len(word) < len(nieuwestr):
                nieuwestr = word
            teller = 0
    return nieuwestr