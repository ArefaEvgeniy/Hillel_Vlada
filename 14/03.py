print("Starting the calculation...")
a = 10
b = 100

print("start")
result = ((10 + b)**2) / a
if result < 0:
    raise ValueError("Result is negative, which is not allowed.")
print("end")
print("The result is:", result)

assert result == 1210
