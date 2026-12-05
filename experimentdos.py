def days_to_goal(start: int, daily: int, goal: int) -> int:
    """
    >>> days_to_goal(5, 3, 14)
    3
    >>> days_to_goal(0, 5, 12)
    3
    >>> days_to_goal(10, 2, 10)
    0
    >>> days_to_goal(15, 2, 10)
    0
    """
    
    teller = 0
    
    while start < goal:
        start += daily
        teller += 1
        
    return teller