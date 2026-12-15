def longest_word_length(s: str) -> int:
    """
    >>> longest_word_length("ik hou van programmeren")
    12
    >>> longest_word_length("een grote appel")
    5
    >>> longest_word_length("python")
    6
    >>> longest_word_length("")
    0
    """
    teller = 0
    grootsteteller = 0
    for teken in s:
        if teken != " ":
            teller += 1
            
        else: 
            if teller > grootsteteller:
                grootsteteller = teller
                teller = 0
        
    if teller > grootsteteller:
        grootsteteller = teller
    
    return grootsteteller