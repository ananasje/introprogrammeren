def normalize_spaces(s: str) -> str:
    """
    >>> normalize_spaces("ik   eet  taart")
    'ik eet taart'
    >>> normalize_spaces("   hallo wereld   ")
    'hallo wereld'
    >>> normalize_spaces("Python")
    'Python'
    >>> normalize_spaces("    ")
    ''
    """ 
    spatie = " "
    spatieteller = 0
    nieuwestr = ""
    for teken in s:
        if teken == " ":
            spatieteller += 1
            nieuwestr += teken
        if teken != " ":
            nieuwestr += 1
            
    
    