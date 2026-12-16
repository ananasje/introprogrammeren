def least_vowely_word(words: list[str]) -> str:
    """
    >>> least_vowely_word(["appel", "kat", "boom"])
    'kat'
    >>> least_vowely_word(["kat", "vis", "pen"])
    'pen'
    >>> least_vowely_word(["", "aap", "fiets"])
    'fiets'
    >>> least_vowely_word(["abc", "xyz", "bcd"])
    'bcd'
    >>> least_vowely_word(["", ""])
    ''
    >>> least_vowely_word([])
    ''
    """ 
    teller = 0
    momenteelkleinste = -1
    klinkers = "aeiou"
    kleinstestr = ""

    for word in words:
        for teken in word:
            if teken in klinkers:
                teller += 1

        if len(word) >= 1:
            if momenteelkleinste == -1 or teller <= momenteelkleinste:
                momenteelkleinste = teller
                kleinstestr = word

        teller = 0

    return kleinstestr
    
                
                
                
                