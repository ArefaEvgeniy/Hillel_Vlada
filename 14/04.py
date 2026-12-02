matrix = [
    [[3, 33, 12, 0], [66, -88, 99], [0, 0, 0]],
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
    [[-1, -2, -3], [-4, -5, -6], [-7, -8, -9]]
]

target = -55

found = False
for (i, row) in enumerate(matrix):
    for (j, column) in enumerate(row):
        for (k, item) in enumerate(column):
            if item == target:
                found = True
                break
        if found:
            break
    if found:
        break

if found:
    print(f"Target {target} found at position: ({i+1}, {j+1}, {k+1})")
else:
    print(f"Target {target} not found in the matrix.")


class TargetFoundException(Exception):
    pass


try:
    for (i, row) in enumerate(matrix):
        for (j, column) in enumerate(row):
            for (k, item) in enumerate(column):
                # s = item / target
                if item == target:
                    raise TargetFoundException()
except TypeError:
    print(f"Error!!")
except TargetFoundException:
    print(f"Target {target} found at position: ({i+1}, {j+1}, {k+1})")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
else:
    print(f"Target {target} not found in the matrix.")
