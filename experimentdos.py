def count_words_with_digits(s: str) -> int:
    """
    >>> count_words_with_digits("kat1 hond2 boom")
    2
    >>> count_words_with_digits("abc123 test")
    1
    >>> count_words_with_digits("  a1  b22   c  ")
    2
    >>> count_words_with_digits("   ")
    0
    """
    numberteller = 0
    hoofdteller = 0
    for teken in s:
        if teken != " ":
            if teken.isdigit():
                numberteller += 1 
        else:
            if numberteller <= 1 and numberteller != 0:
                hoofdteller += 1
                
            numberteller = 0
            
    if numberteller <= 1 and numberteller != 0:
        hoofdteller += 1
    
    return hoofdteller
    
    
    