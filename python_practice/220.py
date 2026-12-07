def func_calc_freq(numbers_param):
    freq_calc = {}
    swapped_dict = {}
    for item in numbers_param:
        freq_calc[item] = freq_calc.get(item,0) + 1
    for key,value in freq_calc.items():
        if value in swapped_dict:
            swapped_dict[value].append(key)
        else:
            swapped_dict[value] = [key]
    return swapped_dict


numbers = [10, 20, 10, 30, 20, 10, 40]
calc_freq = func_calc_freq(numbers)
print(calc_freq)