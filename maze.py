def left_to_right(row, width, x, y):
    for col in range(width):
        print(f"({row}, {col})")
        if col == x and row == y:
            return True
    return False
    
def right_to_left(row, width, x, y):
    for col in range(width -1, -1, -1):
        print(f"({row}, {col})")
        if col == x and row == y:
            return True
    return False
    
def coord(height, width, x, y):
    for level in range(height):
        if level % 2 == 0:
            toolbag_found = left_to_right(level, width, x, y)
        else:
            toolbag_found = right_to_left(level, width, x, y)
            
        if toolbag_found:
            break
        
coord(4, 9, 2, 3)