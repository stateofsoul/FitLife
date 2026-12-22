# Проект FitLife
WATER_ML_PER_KG = 30
ML_PER_LITER = 1000

user_name = input('Как вас зовут? ')
user_age = int(input('Сколько вам полных лет? '))
user_weight = float(input('Введите вес в килограммах, например 70.5: '))
user_height = float(input('Введите рост в метрах, например 1.75: '))

bmi = user_weight / (user_height ** 2)
water_needed = user_weight * WATER_ML_PER_KG / ML_PER_LITER

print(f'\nПривет, {user_name}!')
print(f'Возраст: {user_age}')
print(f'Индекс массы тела (ИМТ): {bmi:.1f}')
print(f'Норма воды в день: {water_needed:.2f} л')
print('Расчет окончен. Будьте здоровы!')
