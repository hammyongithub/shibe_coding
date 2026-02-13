def compute_total(ammount, m):
    
    for month in range(1, m + 1):
        if month % 4 == 0:
            rate = 0.03
        else:
            rate = 0.02
            
        if ammount > 50000:
            rate += 0.0005
            
        ammount = round(ammount * (1 + rate), 2)