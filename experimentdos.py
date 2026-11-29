def count_words_ending_in_digit(s: str) -> int:
    """
    >>> count_words_ending_in_digit("kat1 hond2 boom")
    2
    >>> count_words_ending_in_digit("a1b test2")
    1
    >>> count_words_ending_in_digit("  42   hallo   x9  ")
    2
    >>> count_words_ending_in_digit("")
    0
    """
    teller = 0
    for i in range(1,(len(s))):
        if s[i] == " ":
            if s[i - 1].isdigit():
                teller += 1
    if s != "":
        if s[len(s) - 1].isdigit():
            teller += 1
        
    return teller