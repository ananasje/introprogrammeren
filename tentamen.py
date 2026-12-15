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
    i = 0
    j = 0
    k =0
    while i 