def has_prefix(s: str, prefix: str) -> bool:
    """
    >>> has_prefix("unhappy", "un")
    True
    >>> has_prefix("banana", "ana")
    False
    >>> has_prefix("hi", "hello")
    False
    >>> has_prefix("hello", "")
    True
    """
    
    for i in range(len(prefix)):
        if s[i] != prefix[i]:
            return False
        len(prefix) > len(s)