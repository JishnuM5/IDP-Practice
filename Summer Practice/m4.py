def main():
    print(fun_numbers(2, 16))
    print(fun_numbers(10, 20))
    print(fun_numbers(100, 20))

    filter_long_lines('song.txt', 7)


def fun_numbers(start, stop):
    list = []
    for num in range(start, stop):
        if num % 2 == 0 or num % 5 == 0:
            list.append(num)
    return list


def filter_long_lines(file, word_num):
    with open(file) as f:
        lines = f.read()
    print(lines)


if __name__ == "__main__":
    main()
