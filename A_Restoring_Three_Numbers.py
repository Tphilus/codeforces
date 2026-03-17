nums = list(map(int, input().split()))
nums.sort()

mx_ = nums[-1] # 6
nums.pop()
for i in nums: # 3 4 5 6
    print(mx_ - i, end=" ")