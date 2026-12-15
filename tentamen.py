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
    for word in strs:
        i = 0
        for word in strs:
        while i < len(word):
            nieuwestr += word[i]
            i += 1
    return nieuwestr