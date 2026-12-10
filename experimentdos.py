def count_vowel_endings(s: str) -> int:
    """
    >>> count_vowel_endings("Anna eet pasta")
    2
    >>> count_vowel_endings("ik ga nu")
    2
    >>> count_vowel_endings("boom fiets")
    0
    >>> count_vowel_endings("  ava   ok  oma  ")
    2
    """
    inwoord = False
    teller = 0
    klinkers = "aeiouAEIOU"
    for i in range (len(s)):
        if s[i] != " " and s[i + 1] == " ":
            if s[i] in klinkers:
                teller += 1
    
    return teller
            
                