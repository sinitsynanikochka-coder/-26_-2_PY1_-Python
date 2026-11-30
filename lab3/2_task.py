# TODO Напишите функцию find_common_participants
# Функция для поиска общих участников
def find_common_participants(group1, group2, delimiter=','):
    # Разбиваем строки на списки участников по разделителю
    list1 = group1.split(delimiter)
    list2 = group2.split(delimiter)

    # Находим пересечение множеств (общих участников)
    common = set(list1).intersection(set(list2))

    # Возвращаем отсортированный по алфавиту список
    return sorted(list(common))

participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

# TODO Провеьте работу функции с разделителем отличным от запятой
result = find_common_participants(participants_first_group, participants_second_group, delimiter='|')

print(result)