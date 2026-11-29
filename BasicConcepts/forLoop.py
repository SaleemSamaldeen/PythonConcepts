studentids = [25, 85, 14, 17]  # list of student IDs

marks = [75, 85, 93, 99]  # list of marks, same order as studentids


# Loop 1: iterate directly over the values in the list
# i holds each student ID in turn: 25, 85, 14, 17
for i in studentids:
    print(f"Student ID : {i}")

# Loop 2: iterate over the index positions using range(len(...))
# len(studentids) is 4, so range(4) gives i = 0, 1, 2, 3
# studentids[i] gets the value at that index; i+1 makes the numbering start at 1
for i in range(len(studentids)):
    print(f"Student ID {i+1} : {studentids[i]}")


revenues = [25, 85, 14, 17]  # revenue for each period

expenses = [75, 100, 93, 99]  # expense for each period, same order as revenues

# Loop 3: use the same index i to read matching items from both lists
for i in range(len(revenues)):
    profit = revenues[i] - expenses[i]  # profit = revenue - expense (negative means a loss)
    margin = profit * 100 / revenues[i]  # profit as a percentage of revenue
    print(f"Margin {i+1}: {margin:.2f}")  # :.2f rounds the output to 2 decimal places
