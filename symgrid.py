def symmetric_grid(n):
    for i in range(n):
        left = '_' * i
        right = '_' * (n - 1 - i)
        print(left + '*' + right)
        
def symmetric_grid_for(n):
    for i in range(n):
        row = ""
        for j in range(n):
            if i == j:
                row += "*"
            else:
                row += "_"
        print(row)
        
symmetric_grid(6)

symmetric_grid_for(6)