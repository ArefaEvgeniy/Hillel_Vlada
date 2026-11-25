import time


def get_data():
    def get_procesor_data():
        ...

    def get_process_data():
        ...

    def get_memory_data():
        ...

    data = {}
    data.update(get_procesor_data)
    data.update(get_process_data)
    data.update(get_memory_data)

    return data


def prepare_data(data):
    new_data = []
    ...
    return new_data


def print_data(data):
    ...


def main():
    while True:
        data = get_data()
        new_data = prepare_data(data)
        print_data(new_data)

        time.sleep(3)


main()
