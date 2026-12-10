n = int(input())
nums = []

for _ in range(n):
    nums.insert(0, 1)

print(nums[:100])
print(f'list length: {len(nums)}')
