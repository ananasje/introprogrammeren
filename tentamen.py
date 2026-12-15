def remove_suffix(s: str, suffix: str) -> str:
    """
    >>> remove_suffix("walking", "ing")
    'walk'
    >>> remove_suffix("banana", "ban")
    'banana'
    >>> remove_suffix("hello", "hello")
    ''
    >>> remove_suffix("python", "")
    'python'
    """
    
    nieuwstr = ""
    for 