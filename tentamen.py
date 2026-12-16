def most_digit_word(sentence: str) -> str:
    """
    >>> most_digit_word("abc a12 b123")
    'b123'
    >>> most_digit_word("a1 b2 c3")
    'c3'
    >>> most_digit_word("  test  42a   ")
    '42a'
    >>> most_digit_word("hond           ")
    'hond'
    >>> most_digit_word("")
    ''
    """
    nieuwestr = ""
    grootstestr = ""
    teller = 0
    grootsteteller = 0
    for teken in sentence:
        if teken != " ":
            if teken.isdigit(): 
                teller += 1
                nieuwestr += teken
            else:
                nieuwestr += teken
        
        elif teken == " ":
            if teller >= grootsteteller if teller >= grootsteteller and len(nieuwestr) >= 1:
                    grootsteteller = teller
                    grootstestr = nieuwestr
            nieuwestr = ""
            teller = 0
            
    if teller >= grootsteteller:
        grootsteteller = teller
        grootstestr = nieuwestr       
                
            
    return grootstestr 
                
                
                
                