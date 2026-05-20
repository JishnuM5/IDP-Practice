def switch_pairs(input):
    output = ""
    for i in range(0, len(input)-1, 2):
        output += input[i+1]
        output += input[i]

    if len(input) % 2 != 0:
        output += input[len(input)-1]

    return output


def find_range(list):
    min = max = list[0]
    for j in range(len(list)):
        if list[j] > max:
            max = list[j]
        if list[j] < min:
            min = list[j]

    return max - min + 1


def count_votes(votes):
    zero = one = two = 0
    for i in range(len(votes)):
        if votes[i] == 0:
            zero += 1
        elif votes[i] == 1:
            one += 1
        else:
            two += 1
    return [zero, one, two]


def main():
    print(switch_pairs("example"))
    print(switch_pairs("hello there!"))

    print(find_range([12, 17, 6]))
    print(find_range([12, 12, 12]))
    print(find_range([-10, 2, 4]))

    votes = [1, 0, 1, 1, 2, 0]
    print(count_votes(votes))


if __name__ == "__main__":
    main()
