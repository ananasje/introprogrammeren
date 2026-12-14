def is_palindrome(s: str) -> bool:
    """
    >>> is_palindrome("lepel")
    True
    >>> is_palindrome("appel")
    False
    >>> is_palindrome("abba")
    True
    >>> is_palindrome("")
    True
    """
    
    for i in range (len(s)):
        if s[i] != s[-1 - i]:
            return False
    
    return True
    
    