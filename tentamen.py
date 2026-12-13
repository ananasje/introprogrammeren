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
    positie = index.alfabet(s[i])
    for i in range (len(s)):
        if s[i] in alfabet:
            alfabet[i] = omgekeerd[i]
            nieuwestr += omgekeerd[i]
    
    return nieuwestr