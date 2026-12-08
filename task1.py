def count_digit(number, digit):
    if number < 10:
        if number == digit:
            return 1
        return 0
    last = number % 10
    rest = number // 10
    if last == digit:
        return 1 + count_digit(rest, digit)
    else:
        return count_digit(rest, digit)
print(count_digit(707170, 7))
print(count_digit(12121, 1))
print(count_digit(0, 0))
print(count_digit(1234, 9))
