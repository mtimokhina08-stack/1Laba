import re
def process_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = file.readlines()
    except FileNotFoundError:
        print(f"Ошибка: файл {file_path} не найден")
        exit()
    if not data:
        print(f"Ошибка: файл пустой")
        exit()

    participants = []
    for line in data:
        name, score, team = re.split(r'\s*,\s*', line)
        try:
            score = int(score)
            team = int(team)
        except ValueError:
            print (f"Ошибка преобразования данных в строке: {line}")
            exit()
        participants.append((name, score, team))

    sorted_participants = sorted(participants,key=lambda x: (x[2], -x[1]))

    print("Отсортированный список участников:")
    for participant in sorted_participants:
        print(f"Команда {participant[2]}: {participant[0]} - {participant[1]} баллов")

    try:
        threshold = int(input("Введите минимальный порог баллов: "))
    except ValueError:
        print("Некорректный ввод порога баллов")
        exit()
    if threshold < 0:
        print("Некорректный ввод порога баллов")
        exit()

    high_score_participants = list(filter(lambda x: x[1] > threshold,participants))

    output_wright = input('Введите путь к конечному файлу: ')
    with open(output_wright, 'w', encoding='utf-8') as output_file:
        for participant in high_score_participants:
            output_file.write(f"{participant[0]}\n")

file_path = input("Введите путь к файлу: ")
process_file(file_path)
