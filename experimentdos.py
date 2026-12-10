teller = 0
heeft_cijfer = False

for teken in s:
    if teken in "0123456789":
        heeft_cijfer = True
        

    elif teken == " ":
        if heeft_cijfer == True:
            teller += 1
        heeft_cijfer = False
        
if heeft_cijfer == True:
        teller += 1


return teller