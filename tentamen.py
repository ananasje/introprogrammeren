def encrypt(s: str) -> str:
    """
    >>> encrypt("abc")
    'zyx'
    >>> encrypt("hello")
    'svool'
    >>> encrypt("xyz")
    'cba'
    >>> encrypt("")
    ''
    """
    alfabet = "abcdefghijklmnopqrstuvwxyz"
    omgekeerd = "zyxwvutsrqponmlkjihgfedcba"
    nieuwestr = ""
    positie = alfabet.index(s[i])
    for i in range (len(s)):
        if s[i] in alfabet:
            alfabet[i] = positie
            positie = omgekeerd[i]
            
            nieuwestr += omgekeerd[i]
    
    return nieuwestr