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
    while i < len(word):
        i = 0
        for word in strs:
            nieuwestr += word[i]
            
        i += 1
    return nieuwestr