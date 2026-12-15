def digit_sum_steps(n: int) -> int:
    """
    >>> digit_sum_steps(987)
    2
    >>> digit_sum_steps(9999)
    2
    >>> digit_sum_steps(123)
    1
    >>> digit_sum_steps(7)
    0
    >>> digit_sum_steps(0)
    0
    """
    teller = 0
    totaal = 0
    while n >= 10:
        totaal = 0
        
        while n > 0:
            totaal += n % 10
            n = n // 10
        totaal += n % 10
        
        
        n = n // 10
        
    return teller