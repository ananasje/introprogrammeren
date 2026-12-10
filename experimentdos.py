def count_digit_words(s: str) -> int:
    """
    >>> count_digit_words("abc 12a x9")
    2
    >>> count_digit_words("  3a   test  42 ")
    2
    >>> count_digit_words("a b c")
    0
    >>> count_digit_words("")
    0
    """
    inwoord = False
    teller = 0
    numteller = 0
    for teken in s:
        if teken != " " and inwoord == False:
            inwoord = True
            if teken.isdigit():
                numteller += 1
                
                if numteller >= 1:
                    teller += 1
            
            
        elif teken == " ":
            inwoord = False
            numteller = 0
            
    return teller