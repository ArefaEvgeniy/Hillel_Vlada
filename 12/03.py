with open("my_file_2.txt", "rb") as file:
    print(file.read().decode("Windows-1251"))
