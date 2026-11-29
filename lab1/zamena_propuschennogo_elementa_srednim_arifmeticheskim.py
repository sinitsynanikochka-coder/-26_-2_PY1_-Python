numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]

# TODO заменить значение пропущенного элемента средним арифметическим

# сумма всех чисел, кроме пропуска
total = sum(x for x in numbers if x is not None)

# количество — все элементы, включая пропуск
count = len(numbers)

# среднее арифметическое
average = total / count

# заменяем пропуск средним
numbers = [average if x is None else x for x in numbers]

print("Измененный список:", numbers)
