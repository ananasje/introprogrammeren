def steps_to_one(n: int) -> int:
    """
    >>> steps_to_one(10)
    4
    >>> steps_to_one(8)
    3
    >>> steps_to_one(7)
    4
    >>> steps_to_one(1)
    0
    """
    teller = 0
    
    while n > 1:
        if n % 2 == 0:
            teller += 1
            n = n // 2
        else:
            teller += 1
            n = n - 1
            
    return teller