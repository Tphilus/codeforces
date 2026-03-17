t = int(input())
arr = list(map(int, input().split()))

left , right = 0, t - 1
sereja, dima = 0, 0
turn = 0

while left <= right:
    if arr[left] > arr[right]:
        num_picked = arr[left]
        left += 1
    else:
        num_picked = arr[right]
        right -= 1
    
    if turn % 2 == 0:
        sereja += num_picked
    else:
        dima += num_picked
    
    turn += 1

print(sereja, dima)