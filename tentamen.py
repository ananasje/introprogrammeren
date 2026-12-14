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
    
def select_palindromes(strs: list[str]) -> list[str]:
    """
    >>> select_palindromes(["lepel", "spoon", "ada", "Raar"])
    ['lepel', 'ada']
    >>> select_palindromes(["naruto", "hxh", "bleach"])
    ['hxh']
    >>> select_palindromes([""])
    ['']
    >>> select_palindromes(["abba", "ABBA", " AbBa"])
    ['abba', 'ABBA']
    """
    nieuwelst = []
    
    for s in strs:
        if select_palindromes(s) == True:
            nieuwelst.append(s)
    
    
    return nieuwelst
    
    