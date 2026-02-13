def is_perfect(bouquet, months):
    for n in range(1, months + 1):
        temp_bouquet = bouquet
        while len(temp_bouquet) > 1:
            temp_bouquet = temp_bouquet[1:]
            k = n % len(temp_bouquet)
            temp_bouquet = temp_bouquet[k:] + temp_bouquet[:k]
            
        if temp_bouquet == "P":
            return True
    
    return False

print(is_perfect("RPWWPRRR", 2))