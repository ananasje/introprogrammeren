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
    
    teller = 0
    klinkers = "aeiouAEIOU"
    laatsteletter = range(len)
    for i in range (len(s) -1):
        if s[i] != " " and s[i + 1] == " ":
            if s[i] in klinkers:
                teller += 1
    if i == (len(s) -1):
        if s[i] in klinkers:
            teller += 1
            
    return teller
            
                