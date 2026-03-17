n, m = map(int, input().split())
arr_n = list(map(int, input().split()))
arr_m = list(map(int, input().split()))

merged = []
first, second = 0, 0

while first < n and second < m:
    if arr_n[first] < arr_m[second]:
        merged.append(arr_n[first])
        first += 1
    else:
        merged.append(arr_m[second])
        second += 1

merged.extend(arr_n[first:])
merged.extend(arr_m[second:])

print(*merged)
