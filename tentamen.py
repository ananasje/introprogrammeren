def zip_strings(strs: list[str]) -> str:
    
    """
    >>> zip_strings(["abc", "de", "f"])
    'adfbec'
    >>> zip_strings(["aa", "bb", "cc"])
    'abcabc'
    >>> zip_strings(["hello", "WORLD"])
    'hWeOlRlOd'
    >>> zip_strings(["a", "bcdef"])
    'abcdef'
    >>> zip_strings(["abc", "", "xy"])
    "axbyc"
    >>> zip_strings([])
    ''
    >>> zip_strings([""])
    ''
    """
    
    langste = 0
    for len(word) in strs:
        if len(word) > langste:
            langste = len(word)
            
    nieuwestr = ""
    for i in range (langste):
        for word in strs:
            if i < len(word):
                nieuwestr += word[i]
                
    return nieuwestr
        
        
    
    