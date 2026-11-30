# TODO решите задачу
import json
def task() -> float:
    # Открываем файл с данными (замените 'data.json' на реальное имя вашего файла, если оно другое)
    with open('input.json', 'r', encoding='utf-8') as file:
        data = json.load(file)

    total_sum = 0
    # Проходим по каждому словарю в списке
    for item in data:
        # Умножаем score на weight и добавляем к общей сумме
        total_sum += item['score'] * item['weight']

    # Возвращаем результат, округленный до 3 знаков после запятой
    return round(total_sum, 3)


print(task())
