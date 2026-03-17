target_row = 0
target_col = 0

for i in range(1,6):
    row_data = list(map(int, input().split()))
    
    if 1 in row_data:
        target_row = i
        target_col = row_data.index(1) + 1
        
        break
moves = abs(target_row - 3) + abs(target_col - 3)
print(moves)