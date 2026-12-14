def sort_by_length(words: list[str]) -> list[str]:
    """
    >>> sort_by_length(["appel", "ei", "peer", "kat"])
    ['ei', 'kat', 'peer', 'appel']
    >>> sort_by_length(["bbb", "aaa", "cc", "d"])
    ['d', 'cc', 'aaa', 'bbb']
    >>> sort_by_length(["zebra", "aap", "beer", "kat"])
    ['aap', 'kat', 'beer', 'zebra']
    >>> sort_by_length([])
    []
    """
    alfabet = "abcdefghijklmnopqrstuvwxyz"
    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            if len(words[i]) > len(words[j]):
                words[i], words[j]= words[j], words[i]
                
            elif len(words[i]) == len(words[j]):
                if words[i] > words[j]:
                    words[i], words[j]= words[j], words[i]
    return words
            
            