def select_not_lower(strs: list[str]) -> list[object]:
    """
    >>> select_not_lower(["Roep", "maar", "HALLO"])
    [['Roep', 'HALLO'], 1]
    >>> select_not_lower([""])
    [[''], 0]
    >>> select_not_lower(["ROEPEN", "MAAR", "HALLO"])
    [['ROEPEN', 'MAAR', 'HALLO'], 0]
    >>> select_not_lower(["a", "zeveraar", "ZEVERAAR"])
    [['ZEVERAAR'], 2]
    
    """
    gekozen = []
    aantal_overgeslagen = 0
    for word in strs:
        if word.islower():
            aantal_overgeslagen += 1
        else:
            gekozen.append(word)
    return [gekozen, aantal_overgeslagen]
    
#def zip_strings(strs: list[str]) -> str:
    #"""
    #>>> zip_strings(["abc", "de", "f"])
    #'adfbec'
    #>>> zip_strings(["aa", "bb", "cc"])
    #'abcabc'
    #"""
    
def remove_prefix(s: str, prefix: str) -> str:
    """
    >>>remove_prefix("toedeloe", "toe")
    'deloe'
    >>>remove_prefix("stamppot", "stamp")
    'pot'
    """
    nieuwestr = ""
    for i in range(len(s)):
        for j in range(len(prefix)):
            if s[i] != prefix[j]:
                nieuwestr += s[i]
    
    return nieuwestr
        
    
    
    
    