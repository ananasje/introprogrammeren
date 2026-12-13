 for i in range(len(nums)-1):
        if nums[i] < nums[i+1]:
            return True
        else:
            return False
    
    return True
