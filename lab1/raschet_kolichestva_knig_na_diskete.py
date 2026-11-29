# TODO Найдите количество книг, которое можно разместить на дискете
diskette_mb = 1.44
diskette_bytes = diskette_mb * 1024 * 1024

# Параметры книги
pages = 100
lines_per_page = 50
chars_per_line = 25
bytes_per_char = 4

# Объём одной книги в байтах
book_bytes = pages * lines_per_page * chars_per_line * bytes_per_char

# Сколько целых книг поместится
books_count = int(diskette_bytes // book_bytes)

print("Количество книг, помещающихся на дискету:", books_count)
