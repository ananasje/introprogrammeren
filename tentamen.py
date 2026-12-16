def most_uppercase_word(sentence: str) -> str:
    """
    >>> most_uppercase_word("aBC dEf GH")
    'aBC'
    >>> most_uppercase_word("abc XYZ xY")
    'XYZ'
    >>> most_uppercase_word("  a  b   ")
    'a'
    >>> most_uppercase_word("")
    ''
    """
    grootste = -1
    teller = 0
    nieuwestr = ""
    grootstestr = ""
    for teken in sentence:
        if teken != " ":
            nieuwestr += teken
            if teken.isupper():
                teller += 1
                
        elif teken == " ":
            def most_uppercase_word(sentence: str) -> str:
    """
    >>> most_uppercase_word("aBC dEf GH")
    'aBC'
    >>> most_uppercase_word("abc XYZ xY")
    'XYZ'
    >>> most_uppercase_word("  a  b   ")
    'a'
    >>> most_uppercase_word("")
    ''
    """
    grootste = 0
    teller = -1
    nieuwestr = ""
    grootstestr = ""
    for teken in sentence:
        if teken != " ":
            nieuwestr += teken
            if teken.isupper():
                teller += 1
                
        elif teken == " ":
            if teller > grootste:
                grootste = teller
                grootstestr = nieuwestr
            nieuwestr = ""
            teller = 0
            
    if teller > grootste:
        grootste = teller
        grootstestr = nieuwestr
    return grootstestr
                grootste = teller
                grootstestr = nieuwestr
            nieuwestr = ""
            teller = 0
            
    if teller > grootste:
        grootste = teller
        grootstestr = nieuwestr
    return grootstestr