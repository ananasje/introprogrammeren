def longest_word(s: str) -> int:
    """
    >>> longest_word("ik studeer python")
    7
    >>> longest_word("kat hond")
    4
    >>> longest_word("  a   appel  ")
    5
    >>> longest_word("")
    0
    """
    teller = 0
    langste = 0
    for teken in s:
        if teken != " ":
            teller += 1
        else:
            if teller > langste:
                langste = teller
                teller = 0
    if teller > langste:
        langste = teller
    return langste