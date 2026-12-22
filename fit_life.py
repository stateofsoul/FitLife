"""FitLife. Рассчитываем индекс массы тела и количество воды на день."""

from math import isfinite

WATER_ML_PER_KG = 30
ML_PER_LITER = 1000


def main():
    """Запросить данные и вывести личный отчёт FitLife."""
    try:
        user_name = input('Как тебя зовут? ').strip()
        if not user_name:
            print('Укажи своё имя.')
            return

        user_age = int(input('Сколько тебе полных лет? '))
        weight_text = input('Вес в килограммах (например, 72.5): ')
        user_weight = float(weight_text.replace(',', '.'))
        height_text = input('Рост в метрах (например, 1.75): ')
        user_height = float(height_text.replace(',', '.'))
    except ValueError:
        print('Укажи возраст целым числом, вес в кг и рост в метрах.')
        return
    except EOFError:
        print('Для расчёта нужны имя, возраст, вес и рост.')
        return

    if user_age <= 0 or user_weight <= 0 or user_height <= 0:
        print('Возраст, вес и рост должны быть больше нуля.')
        return

    try:
        bmi = user_weight / user_height ** 2
        water_needed = user_weight * WATER_ML_PER_KG / ML_PER_LITER
    except ArithmeticError:
        print('Проверь рост. Укажи его в метрах, например 1.75.')
        return

    if not isfinite(bmi) or not isfinite(water_needed) or bmi == 0:
        print('Проверь вес и рост. Введи обычные числа.')
        return

    print(f'\nПривет, {user_name}!')
    print(f'Возраст: {user_age}')
    print(f'Индекс массы тела (ИМТ): {bmi:.1f}')
    print(f'Норма воды в день: {water_needed:.2f} л')
    print('Расчет окончен. Будьте здоровы!')


if __name__ == '__main__':
    main()
