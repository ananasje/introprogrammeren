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
        if s[i] in alfabet:
            positie = alfabet.index(s[i])
            nieuwestr += nieuwestr += omgekeerd[positie]
    
    return nieuwestr