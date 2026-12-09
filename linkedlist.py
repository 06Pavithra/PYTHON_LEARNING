
# Read number of plants
n = int(input("Enter number of plants: "))

# Read plant IDs
ids = list(map(int, input("Enter plant IDs: ").split()))

# Read two IDs to swap
x, y = map(int, input("Enter two IDs to swap: ").split())

# Find the positions of both IDs
i = ids.index(x)
j = ids.index(y)

# Swap the two IDs
ids[i], ids[j] = ids[j], ids[i]

# Print the modified list
print("Modified list:", *ids)

    