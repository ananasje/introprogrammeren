def remove_repeated_prefix(s: str, prefix: str) -> str:
    """
    >>> remove_repeated_prefix("hahaha!", "ha")
    '!'
    >>> remove_repeated_prefix("bananaban", "ban")
    'anaban'
    >>> remove_repeated_prefix("abcabcabc", "abc")
    ''
    >>> remove_repeated_prefix("python", "")
    'python'
    >>> remove_repeated_prefix("kat", "hond")
    'kat'
    """
    
    if len(prefix) > len(s):
        return s
    grens = len(prefix)
    heeftprefix = True
    for i in range(len(s)):
        if s[i] 