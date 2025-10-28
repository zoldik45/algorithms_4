import random
import time


def generate_tuple(n, a, b):
    return tuple(random.randint(a, b) for _ in range(n))


def count_divisible_by_3(numbers):
    return len([x for x in numbers if x % 3 == 0])


def notes_dict():
    notes = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    frequencies = [261.63, 277.18, 293.66, 311.13, 329.63, 349.23, 369.99, 392.00, 415.30, 440.00, 466.16, 493.88]

    # Создаем базовый словарь нот и частот
    note_freq = {notes[i]: frequencies[i] for i in range(len(notes))}

    return note_freq


def test_operations(data_sizes):
    """Тестирование операций на данных разного размера."""
    results = []
    for size in data_sizes:
        print(f"\n=== Тестирование для размера данных: {size} ===")
        result = {'size': size}

        # 1. Генерация кортежа чисел
        print("\n1. Генерация кортежа случайных чисел:")
        start = time.time()
        a = random.randint(1, 100)
        b = random.randint(1, 100)
        numbers_tuple = generate_tuple(size, min(a,b), max(a, b))
        end = time.time()
        print(f"Сгенерировано чисел: {len(numbers_tuple)}")
        print("Пример чисел:", numbers_tuple[:10] if len(numbers_tuple) > 10 else numbers_tuple)
        result['generate_tuple_time'] = end - start
        result['generate_tuple_complexity'] = 'O(n)'

        # 2. Подсчет чисел, кратных 3
        start = time.time()
        divisible_count = count_divisible_by_3(numbers_tuple)
        end = time.time()
        print(f"\n2. Количество чисел, кратных 3: {divisible_count}")
        result['count_divisible_time'] = end - start
        result['count_divisible_complexity'] = 'O(n)'

        # 3. Создание словаря музыкальных нот
        start = time.time()
        music_notes = notes_dict()
        end = time.time()
        print("\n3. Словарь музыкальных нот от C до B:")
        print(music_notes)
        result['music_notes_time'] = end - start
        result['music_notes_complexity'] = 'O(1)'

        results.append(result)
    return results


# демонстрация и анализ результатов тестирования
def generate_report(results):
    """Генерация отчёта о результатах тестирования."""
    print("\nПодробный отчёт о результатах тестирования:")
    print("-" * 80)
    print(f"{'Размер данных':<15} | {'Операция':<25} | {'Время (с)':<15} | {'Сложность':<15}")
    print("-" * 80)

    for res in results:
        print(
            f"{res['size']:<15} | {'Генерация кортежа':<25} | {res['generate_tuple_time']:<15.6f} | {res['generate_tuple_complexity']:<15}")
        print(
            f"{res['size']:<15} | {'Подсчет кратных 3':<25} | {res['count_divisible_time']:<15.6f} | {res['count_divisible_complexity']:<15}")
        print(
            f"{res['size']:<15} | {'Словарь нот':<25} | {res['music_notes_time']:<15.6f} | {res['music_notes_complexity']:<15}")
        print("-" * 80)


# Основная программа
if __name__ == "__main__":
    # Тестируем на разных размерах данных
    data_sizes = [10, 100, 1000, 10000]
    test_results = test_operations(data_sizes)

    # Генерируем отчёт
    generate_report(test_results)