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
    
    eenspatie = False
    nieuwestr = ""
    for teken in s:
        if teken == " "
        eenspatie = True
        and eenspatie == False:
            nieuwestr += teken
            eenspatie = True
            
        elif teken != " ":
            nieuwestr += teken
            eenspatie = False
    
    return nieuwestr
            
    
    