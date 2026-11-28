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
    eenspatie = False
    nieuwestr = ""
    for teken in s:
        if teken == " " and eenspatie == False:
            eenspatie = True
            nieuwestr += teken
        elif teken != " ":
            nieuwestr += teken
            eenspatie = False
    
    return nieuwestr
            
    
    