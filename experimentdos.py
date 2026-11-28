def count_short_words(s: str) -> int:
    """
    >>> count_short_words("ik eet een boterham")
    3
    >>> count_short_words("Python is LEK")
    2
    >>> count_short_words("  een  kat   en hond  ")
    3
    >>> count_short_words("")
    0
    """
    
    
    kleinewoordteller = 0
    teller = 0
    
    for teken in s:
        
        if teken != " ":
            teller += 1
            
        else:
            if teller <= 3 and teller != 0:
                    kleinewoordteller += 1
                    
            teller = 0
    if teller <= 3 and teller != 0:
        kleinewoordteller += 1
        
    return kleinewoordteller
    