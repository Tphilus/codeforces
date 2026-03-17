n = int(input()) 
arr = [int(input()) for _ in range(n)] 

won = set(arr)
counts = 0
for i in won:
    counts += i

if counts == n:
    print("YES")
else:
    print("NO")