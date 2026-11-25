with open("my_file.txt", encoding="utf-8") as file:
    data = file.read(10)
    data_2 = file.read(10)
    data_3 = file.read(11)

print(data)
print(data_2)
print(data_3)

with open("my_file.txt", encoding="utf-8") as file:
    print(file.readline().strip())
    print(file.readline().strip())
    print(file.readline().strip())

with open("my_file.txt", encoding="utf-8") as file:
    print(file.readlines())
