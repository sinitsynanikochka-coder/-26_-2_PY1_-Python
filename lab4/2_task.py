# TODO импортировать необходимые молули
import csv
import json

INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"


def task() -> None:
    # Считываем содержимое csv файла
    with open(INPUT_FILENAME, 'r', encoding='utf-8') as csv_file:
        # Используем DictReader, чтобы автоматически сделать первую строку заголовками (ключами)
        reader = csv.DictReader(csv_file)
        # Преобразуем итератор в список словарей
        data = list(reader)

    # Сериализуем в JSON файл с отступами равными 4
    with open(OUTPUT_FILENAME, 'w', encoding='utf-8') as json_file:
        # ensure_ascii=False нужен, чтобы русские буквы не превращались в \u0410\u0411...
        json.dump(data, json_file, indent=4, ensure_ascii=False)


if __name__ == '__main__':
    # Нужно для проверки
    task()

    with open(OUTPUT_FILENAME) as output_f:
        for line in output_f:
            print(line, end="")
