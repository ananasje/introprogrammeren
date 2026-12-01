def count_long_words(sentence: str, limit: int) -> int:
    """
    >>> count_long_words("ik ben vandaag thuis", 3)
    2
    >>> count_long_words("een mooie dag", 3)
    1
    >>> count_long_words("  zon  maan ", 3)
    1
    >>> count_long_words("", 2)
    0
    """
    teller = 0
    hoofdteller = 0
    for teken in sentence:
        if teken != " ":
            teller += 1
        else:
            if teller > limit:
                hoofdteller += 1:
            teller = 0
        
        if teller > limit:
            hoofdteller += 1
            
    return hoofdteller  
          
    