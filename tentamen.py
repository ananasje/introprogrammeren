def reverse_number(n: int) -> int:
    """
    >>> reverse_number(1234)
    4321
    >>> reverse_number(120)
    21
    >>> reverse_number(507)
    705
    >>> reverse_number(8)
    8
    >>> reverse_number(0)
    0
    """
    totaal = 0
    while n > 0:
        totaal = totaal * 10 + n % 10:
            n = n // 10
    
    return totaal