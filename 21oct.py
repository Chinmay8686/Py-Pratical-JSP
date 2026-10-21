def get_max(*num):
    if len(num) == 0:
        return None

    max_num = num[0]

    for n in num:
        if n > max_num:
            max_num = n

    return max_num


print(get_max(12, 23, 34, 67, 1))
print(get_max('A', 'AB', 'ABC', 'ABCD', 'ABCDS'))