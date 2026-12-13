def duplicate_values(nums: list[int]) -> list[int]:
    """
    >>> duplicate_values([4, 2, 4, 3, 2, 2])
    [4, 2]
    >>> duplicate_values([5, 5, 5])
    [5]
    >>> duplicate_values([1, 2, 3, 4])
    []
    >>> duplicate_values([])
    []
    >>> duplicate_values([7, 3, 7, 3, 9])
    [7, 3]
    """
    
    nieuwelst = []
    zakje = []
    for i in range(len(nums)):
        for j in range(i +1, len(nums)):
            if nums[i] == nums[j]:
                if nums[i] not in zakje:
                    nieuwelst.append(nums[i])
                    nieuwelst.append
                else:
                    nieuwelst.append
    
    return nieuwelst
    
    
    