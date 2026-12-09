class MyStr(str):
    def __next__(self):
        if self.index < len(self.value):
            result = self.value[self.index].title()
            result = result.replace(",", "").replace(".", "").replace("!", "")
            self.index += 1
            # if self.index == len(self.value):
            #     self.index = 0
            return result
        else:
            raise StopIteration

    def __iter__(self):
        self.index = 0
        self.value = self.split()
        return self


my_str = MyStr("Hello, World! This IS a SaMpLe string.")

for item in my_str:
    print(item)
