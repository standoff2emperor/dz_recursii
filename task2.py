def count_numbers(data):
    a = 0
    for item in data:
        if type(item) == list:
            a = a + count_numbers(item)
        else:
            a = a + 1
    return a
a = [2, [5, 7], [], [9, [1, 3]]]
print(count_numbers(a))
print(count_numbers([]))
print(count_numbers([[], [[]]]))
print(count_numbers([1, [2, [3]], 4]))
