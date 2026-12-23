from math import isfinite

WATER_ML_PER_KG = 30
ML_PER_LITER = 1000


def read_age():
    """Запрашивает возраст в полных годах."""
    while True:
        try:
            age = int(input('Сколько вам полных лет? '))
        except ValueError:
            print('Введите возраст целым числом.')
            continue
        if age > 0:
            return age
        print('Возраст должен быть больше нуля.')


def read_measurement(prompt):
    """Запрашивает вес или рост и принимает дроби с точкой или запятой."""
    while True:
        try:
            value = float(input(prompt).replace(',', '.'))
        except ValueError:
            print('Введите число без единиц измерения.')
            continue
        if isfinite(value) and value > 0:
            return value
        print('Введите число больше нуля.')


try:
    user_name = input('Здравствуйте! Как вас зовут? ').strip()
    while not user_name:
        user_name = input('Введите имя: ').strip()
    user_age = read_age()
    user_weight = read_measurement('Введите вес в кг, например 70.5: ')
    user_height = read_measurement('Введите рост в метрах, например 1.75: ')
except EOFError:
    print('\nВвод прерван.')
    raise SystemExit

# рассчитываем индекс массы тела и норму воды в литрах
bmi = round(user_weight / user_height ** 2, 1)
water_needed = user_weight * WATER_ML_PER_KG / ML_PER_LITER

print(f'\nОтчёт для пользователя: {user_name}')
print(f'Возраст: {user_age}')
print(f'Индекс массы тела (ИМТ): {bmi}')
print(f'Норма воды в день: {water_needed:.2f} л')
print('Расчёт окончен. Будьте здоровы!')
