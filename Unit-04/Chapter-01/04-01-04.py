n = int(input())
numbers = []

for i in range(n):
    numbers.insert(0, 1)

print(numbers[:100])
print(f"list length: {len(numbers)}")
