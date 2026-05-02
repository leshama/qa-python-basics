# Открываем файл log.txt для чтения
with open("log.txt", "r", encoding="utf-8") as file:
    logs = file.readlines()

# Создаем пустой словарь для хранения ошибок и их количества
errors = {}

# Проходим по каждой строке из файла
for line in logs:
    # Убираем лишние пробелы и переносы строк
    line = line.strip()

    # Проверяем, начинается ли строка со слова ERROR
    if line.startswith("ERROR"):
        # Убираем слово ERROR, чтобы оставить только текст ошибки
        error_text = line.replace("ERROR", "").strip()

        # Если такая ошибка уже была — увеличиваем счетчик на 1
        # Если ошибки еще не было — создаем ее со значением 1
        errors[error_text] = errors.get(error_text, 0) + 1

# Выводим статистику найденных ошибок
print("Статистика ошибок:")
for error, count in errors.items():
    print(f"{error}: {count}")