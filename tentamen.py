def sum_digits(n: int) -> int:
    
    """
    >>> sum_digits(1234)
    10
    >>> sum_digits(987)
    24
    >>> sum_digits(1005)
    6
    >>> sum_digits(0)
    0
    """
    totaal = 0
    i = 0
    teller = 0
    
    if n == 0:
        return 1
    
    while n > 0:
         totaal += n % 10 
         n = n // 10
    
    return totaal
    