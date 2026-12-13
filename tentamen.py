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
    for i in range (len(s)):
        positie = alfabet.index(s[i])
        if s[i] in alfabet:
            positie in omgekeerd
            nieuwestr += omgekeerd[i]
    
    return nieuwestr