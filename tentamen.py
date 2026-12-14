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
    if len(prefix) > len(s):
        return False
    for i in range(len(prefix)):
        if s[i] != prefix[i]:
            return False
    if len(prefix) > len(s)