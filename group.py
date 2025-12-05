

# Список студентов (10 человек)
groupmates = [
    {
        "name": "Александр",
        "surname": "Иванов",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [4, 3, 5]
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Кирилл",
        "surname": "Смирнов",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Мария",
        "surname": "Сидорова",
        "exams": ["Математика", "Физика", "Химия"],
        "marks": [5, 4, 5]
    },
    {
        "name": "Анна",
        "surname": "Кузнецова",
        "exams": ["Программирование", "Базы данных", "Алгоритмы"],
        "marks": [5, 5, 4]
    },
    {
        "name": "Дмитрий",
        "surname": "Васильев",
        "exams": ["Экономика", "Маркетинг", "Менеджмент"],
        "marks": [3, 4, 3]
    },
    {
        "name": "Елена",
        "surname": "Попова",
        "exams": ["Английский", "Немецкий", "Французский"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Сергей",
        "surname": "Соколов",
        "exams": ["Рисование", "Музыка", "Литература"],
        "marks": [4, 3, 4]
    },
    {
        "name": "Ольга",
        "surname": "Морозова",
        "exams": ["Биология", "Экология", "Генетика"],
        "marks": [5, 4, 5]
    },
    {
        "name": "Павел",
        "surname": "Волков",
        "exams": ["Статистика", "Анализ данных", "Машинное обучение"],
        "marks": [4, 4, 5]
    }
]


# Функция для вычисления среднего балла
def calculate_average(marks):
    if len(marks) == 0:
        return 0
    return sum(marks) / len(marks)


# Функция вывода студентов в виде таблицы
def print_students(students):
    print("=" * 80)
    print(f"{'Имя':<15} {'Фамилия':<15} {'Экзамены':<40} {'Оценки':<20} {'Средний балл':<10}")
    print("-" * 80)

    for student in students:
        avg = calculate_average(student["marks"])
        exams_str = ", ".join(student["exams"])
        marks_str = ", ".join(map(str, student["marks"]))
        print(f"{student['name']:<15} {student['surname']:<15} {exams_str:<40} {marks_str:<20} {avg:<10.2f}")

    print("=" * 80)
    print(f"Всего студентов: {len(students)}")
    print()


# Функция фильтрации студентов по среднему баллу
def filter_by_average_mark(students, min_average):
    filtered = []
    for student in students:
        avg = calculate_average(student["marks"])
        if avg > min_average:
            filtered.append(student)
    return filtered


# Функция для вывода статистики по группе
def show_group_statistics(students):
    if not students:
        print("Нет данных о студентах")
        return

    total_students = len(students)
    all_marks = []

    for student in students:
        all_marks.extend(student["marks"])

    if all_marks:
        avg_all = sum(all_marks) / len(all_marks)
        max_avg = max(calculate_average(s["marks"]) for s in students)
        min_avg = min(calculate_average(s["marks"]) for s in students)

        print("\n СТАТИСТИКА ПО ГРУППЕ:")
        print(f"Количество студентов: {total_students}")
        print(f"Средний балл по всем предметам: {avg_all:.2f}")
        print(f"Максимальный средний балл у студента: {max_avg:.2f}")
        print(f"Минимальный средний балл у студента: {min_avg:.2f}")
        print("-" * 50)


# Основная программа
def main():
    print("ЛАБОРАТОРНАЯ РАБОТА №1: ФИЛЬТРАЦИЯ СТУДЕНТОВ")
    print()

    # Выводим всех студентов
    print(" ВСЕ СТУДЕНТЫ ГРУППЫ:")
    print_students(groupmates)

    # Показываем статистику
    show_group_statistics(groupmates)

    # Фильтрация по среднему баллу
    while True:
        try:
            min_average = float(input("Введите минимальный средний балл для фильтрации (например, 4.0): "))
            break
        except ValueError:
            print("Ошибка! Введите число (например: 3.5, 4.0, 4.5)")
            continue

    # Фильтруем студентов
    filtered_students = filter_by_average_mark(groupmates, min_average)

    # Выводим результат фильтрации
    print(f"\n СТУДЕНТЫ С БАЛЛОМ ВЫШЕ {min_average}:")
    if filtered_students:
        print_students(filtered_students)

        # Показываем статистику по отфильтрованным студентам
        show_group_statistics(filtered_students)
    else:
        print(f"Нет студентов со средним баллом выше {min_average}")

    # Дополнительно: группировка по диапазонам баллов
    print("\n РАСПРЕДЕЛЕНИЕ СТУДЕНТОВ ПО БАЛЛАМ:")
    ranges = {
        "Отлично (4.5-5.0)": 0,
        "Хорошо (4.0-4.49)": 0,
        "Удовлетворительно (3.0-3.99)": 0,
        "Неудовлетворительно (ниже 3.0)": 0
    }

    for student in groupmates:
        avg = calculate_average(student["marks"])
        if avg >= 4.5:
            ranges["Отлично (4.5-5.0)"] += 1
        elif avg >= 4.0:
            ranges["Хорошо (4.0-4.49)"] += 1
        elif avg >= 3.0:
            ranges["Удовлетворительно (3.0-3.99)"] += 1
        else:
            ranges["Неудовлетворительно (ниже 3.0)"] += 1

    for range_name, count in ranges.items():
        print(f"{range_name}: {count} студентов")


# Запуск программы
if __name__ == "__main__":
    main()