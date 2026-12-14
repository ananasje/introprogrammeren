def remove_prefix(s: str, prefix: str) -> str:
    """
    >>> remove_prefix("unhappy", "un")
    'happy'
    >>> remove_prefix("banana", "ana")
    'banana'
    >>> remove_prefix("hello", "hello")
    ''
    >>> remove_prefix("hello", "")
    'hello'
    """
    nieuwestr = ""
    
    for i in range(len(s)):
        if s[i] != prefix[i]:
            nieuwestr += s[i]
    return nieuwestr