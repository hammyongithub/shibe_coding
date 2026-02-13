def molar_mass(chem, table):
    mr = 0
    i = 0
    n = len(chem)
    
    while i < n:
        atom = chem[i] # S4BO5 # S42F
        i += 1
        
        count_str = ''
        while i < n and chem[i].isdigit():
            count_str += chem[i]
            i += 1
            
        if count_str == '':
            count = 1
        else:
            count = int(count_str)
            
        if atom in table:
            mr += table[atom] * count
            
def molar_mass_for(chem, table): 
    atom = ''
    mr = 0
    for i in chem:
        if i.isalpha():
            atom = i
            mr += table[i]
        elif i.isdigit():
            count = int(i) - 1
            mr += table[atom] * count
    return mr