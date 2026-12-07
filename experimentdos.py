def digit_sum(n: int) -> int:
    """
    >>> digit_sum(507)
    12
    >>> digit_sum(1234)
    10
    >>> digit_sum(9)
    9
    >>> digit_sum(0)
    0
    """
    
    totaal = 0
    while n > 0:
        totaal += n % 10
        n = n // 10
        
    return totaal