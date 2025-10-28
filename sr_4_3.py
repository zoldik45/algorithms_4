# импорт библиотек
import random
import time


# описание функций
def generate_random_strings(n, min_len=3, max_len=6):
    digits = '56789'
    return tuple(
        ''.join(random.choice(digits) for _ in range(random.randint(min_len, max_len)))
        for _ in range(n)
    )


def count_sevens_in_strings(strings):
    return {s: s.count('7') for s in strings}


def generate_divisible_by_5_dict(n):
    start_num = 20
    if n < start_num:
        return {}
    return {i: i % 5 == 0 for i in range(start_num, n + 1)}


# тестирование функциональности
def test_operations(data_sizes):
    """Тестирование операций на данных разного размера."""
    results = []
    for size in data_sizes:
        print(f"\n=== Тестирование для размера данных: {size} ===")
        result = {'size': size}

        # 1. Генерация кортежа строк
        print("\n1. Генерация случайных строк (цифры 5-9):")
        start = time.time()
        strings = generate_random_strings(size)
        end = time.time()
        print(f"Сгенерировано строк: {len(strings)}")
        print("Пример строк:", strings[:3] if len(strings) > 3 else strings)
        result['generate_strings_time'] = end - start
        result['generate_strings_complexity'] = 'O(n * m)'

        # 2. Создание словаря с количеством цифр 7
        start = time.time()
        sevens_dict = count_sevens_in_strings(strings)
        end = time.time()
        print("\n2. Словарь с количеством цифр 7 в строках (первые 3 записи):")
        for i, (k, v) in enumerate(sevens_dict.items()):
            if i >= 3:
                break
            print(f"'{k}': {v}")
        result['sevens_dict_time'] = end - start
        result['sevens_dict_complexity'] = 'O(n)'

        # 3. Создание словаря деления на 5
        start = time.time()
        divisible_dict = generate_divisible_by_5_dict(size)
        end = time.time()
        print("\n3. Словарь деления на 5 для чисел от 20 до n (первые 3 записи):")
        for i, (k, v) in enumerate(divisible_dict.items()):
            if i >= 3:
                break
            print(f"{k}: {v}")
        result['divisible_dict_time'] = end - start
        result['divisible_dict_complexity'] = 'O(n)'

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
            f"{res['size']:<15} | {'Генерация строк':<25} | {res['generate_strings_time']:<15.6f} | {res['generate_strings_complexity']:<15}")
        print(
            f"{res['size']:<15} | {'Словарь цифр 7':<25} | {res['sevens_dict_time']:<15.6f} | {res['sevens_dict_complexity']:<15}")
        print(
            f"{res['size']:<15} | {'Словарь деления на 5':<25} | {res['divisible_dict_time']:<15.6f} | {res['divisible_dict_complexity']:<15}")
        print("-" * 80)


# Основная программа
if __name__ == "__main__":
    # Тестируем на разных размерах данных
    data_sizes = [10, 100, 1000, 10000]
    test_results = test_operations(data_sizes)

    # Генерируем отчёт
    generate_report(test_results)