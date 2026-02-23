from datetime import datetime, date

print("Введите дату рождения в формате ДД.ММ.ГГГГ:")

date_str= input().strip()
if not date_str:
    print ("Введена пустая строка!")
    exit()

try:
    birth_date = datetime.strptime(date_str, "%d.%m.%Y").date()
except ValueError:
    print ("Неверный формат даты!")
    exit()

today = date.today()

if birth_date > today:
    print ("Дата рождения не может быть в будущем!")
    exit()

days_passed = (today - birth_date).days
print(f"Со дня рождения прошло {days_passed} дней")
