my_str = "Это строка с русскими буквами"

file = open("my_file.txt", "w", encoding="utf-8")
file.write(my_str)
file.close()

try:
    file = open("my_file_2.txt", "w")
    file.write(my_str)
finally:
    file.close()

