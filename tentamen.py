def zip_strings(strs: list[str]) -> str:
    """
    >>> zip_strings(["abc", "de", "f"])
    'adfbec'
    >>> zip_strings(["aa", "bb", "cc"])
    'abcabc'
    >>> zip_strings(["", "abc", "xy"])
    'axbyc'
    >>> zip_strings([])
    ''
    """
    nieuwestr = ""
    grootste = 0
    for word in strs:
        if len(word) > grootste:
            grootste = len(word)
            
    for i in range(len(strs)):
        for word in strs:
            if i < len(word):
                nieuwestr += word[i]
    return nieuwestr