def func(a, b):
    print("Starting the calculation...")
    try:
        print("start")
        result = ((10 + b)**2) / a
        print("end")
    except ZeroDivisionError:
        print("Error: Division by zero occurred.")
        result = None
    except IndexError:
        print("Error: Index out of range.")
        result = -10

    print("Function completed.")

    return result


d = 100
c = "0"
try:
    output = func(c, d)
except TypeError:
    print("Error: Invalid type for division.")
    output = 0

print("The result is:", output)
