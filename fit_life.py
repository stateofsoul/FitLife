# Проект FitLife
WATER_ML_PER_KG = 30
ML_PER_LITER = 1000

user_name = input('Здравствуйте! Как вас зовут? ')
user_age = int(input('Сколько вам полных лет? '))
user_weight = float(input('Введите вес в килограммах, например 70.5: '))
user_height = float(input('Введите рост в метрах, например 1.75: '))

# Рассчитываем индекс массы тела и норму воды в литрах.
bmi = user_weight / (user_height ** 2)
bmi = round(bmi, 1)
water_ml = user_weight * WATER_ML_PER_KG
water_needed = water_ml / ML_PER_LITER

print(f'\nОтчёт для пользователя: {user_name}')
print(f'Возраст: {user_age}')
print(f'Индекс массы тела (ИМТ): {bmi}')
print(f'Норма воды в день: {water_needed:.2f} л')
print('Расчёт окончен. Будьте здоровы!')
