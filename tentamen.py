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
    while i < len(n):
        if n[i].isdigit():
            teller += 1
        i += 1
            
    return teller
    
    
    