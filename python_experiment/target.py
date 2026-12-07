#!/usr/bin/python
nums = [2, 7, 11, 15, 7, 2]
target = 9

# Dictionary to store seen numbers and their indices
seen = {}

# A set to store result pairs (to avoid duplicates)
result = set()

# Loop through the list with index and value
for i, num in enumerate(nums):
    # Step 1: Calculate the complement
    comp = target - num

    # Step 2: Check if complement was seen before
    if comp in seen:
        # Get all indices where complement appeared
        for j in seen[comp]:
            # Step 3: Create a pair of indices
            pair = (i, j)

            # Step 4: Sort the pair to avoid duplicates like (i,j) and (j,i)
            sorted_pair = tuple(sorted(pair))

            # Step 5: Add the pair to the result set
            result.add(sorted_pair)

    # Step 6: Add current number and index to 'seen'
    if num not in seen:
        seen[num] = []
    seen[num].append(i)
    print("hello world")

# Convert result set to list
print(list(result))

