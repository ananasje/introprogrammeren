def alternate_case(s: str) -> str:
    """
    >>> alternate_case("python")
    'PyThOn'
    >>> alternate_case("HELLO")
    'HeLlO'
    >>> alternate_case("a")
    'A'
    >>> alternate_case("")
    ''
    """
    nieuwestr = ""
    for i in range(len(s)):
        nieuwestr += i