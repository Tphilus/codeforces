n, m = list(map(int, input().split()))
arr_n = list(map(int, input().split()))
arr_m = list(map(int, input().split()))

i = 0
result = []

for j in range(m):
    while i < n and arr_n[i] < arr_m[j]:
        i += 1
    
    result.append(i)

print(*result)