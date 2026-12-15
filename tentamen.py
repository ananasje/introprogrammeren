def count_digits(n: int) -> int:
    """
    >>> count_digits(12345)
    5
    >>> count_digits(8)
    1
    >>> count_digits(1000)
    4
    >>> count_digits(0)
    1
    """
    
    i = 0
    teller = 0
    if n == 0:
        return 1
        
    while n > 0:
        n = n // 10
        teller += 1
            
    return teller
    
    
    