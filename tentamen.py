def count_even_digits(n: int) -> int:
    """
    >>> count_even_digits(123456)
    3
    >>> count_even_digits(1357)
    0
    >>> count_even_digits(2048)
    4
    >>> count_even_digits(0)
    1
    """
    teller = 0
    i = 0
    totaal = 0
    if n == 0:
        teller += 1
    while n > 0:
        totaal = n % 10 
        if totaal % 2 == 0:
            teller += 1
        n = n // 10
    
    return teller