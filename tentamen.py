def largest_digit(n: int) -> int:
    """
    >>> largest_digit(5273)
    7
    >>> largest_digit(9871)
    9
    >>> largest_digit(333)
    3
    >>> largest_digit(8)
    8
    >>> largest_digit(0)
    0
    """
    getal = 0
    grootste = 0
    while n > 0:
        getal = n % 10
        if getal > grootste:
            grootste = getal
        n = n // 10
    
    return grootste 
                
                