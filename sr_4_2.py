# импорт библиотек
import random
import time
import string
import matplotlib.pyplot as plt
import statistics


# описание функций
def generate_random_tuple(n):
    return tuple(random.randint(-n // 2, n // 2) for _ in range(n))


def remove_value(t, del_val):
    return tuple(x for x in t if x != del_val)


def generate_char_dict(a, b, n):
    char_range = [chr(i) for i in range(ord(a), ord(b) + 1)]
    return {char: random.randint(1, n) for char in char_range}


def swap_dict(d):
    return {v: k for k, v in d.items()}


def calculate_variance(t):
    if len(t) > 1:
        return statistics.variance(t)
    return 0


def sum_dict_values(d):
    return sum(d.values())


# тестирование функциональности
def test_operations(data_sizes):
    results = []
    for size in data_sizes:
        print(f"\nРазмер данных: {size}")

        # Тестирование операций с кортежем
        start_time = time.time()
        random_tuple = generate_random_tuple(size)
        del_val = random.randint(-size // 2, size // 2)
        tuple_no_del = remove_value(random_tuple, del_val)
        variance = calculate_variance(random_tuple)
        tuple_time = time.time() - start_time

        # Тестирование операций со словарем
        start_time = time.time()
        a = 'A'
        b = chr(ord('A') + min(size, 10))
        random_dict = generate_char_dict(a, b, size)
        swapped_dict = swap_dict(random_dict)
        dict_sum = sum_dict_values(random_dict)
        dict_time = time.time() - start_time

        results.append({
            'size': size,
            'tuple_time': tuple_time,
            'dict_time': dict_time,
            'tuple_size': len(tuple_no_del),
            'dict_size': len(swapped_dict),
            'variance': variance,
            'dict_sum': dict_sum
        })

        # Вывод промежуточных результатов
        print("Кортеж:")
        print(f"Исходный: {random_tuple[:10]}... (len={len(random_tuple)})")
        print(f"Без значений {del_val}: {tuple_no_del[:10]}... (len={len(tuple_no_del)})")
        print(f"Дисперсия: {variance:.2f}")
        print("Словарь:")
        print(f"Исходный: {dict(list(random_dict.items())[:3])}...")
        print(f"После обмена: {dict(list(swapped_dict.items())[:3])}...")
        print(f"Сумма значений: {dict_sum}")
        print(f"Время: кортеж={tuple_time:.6f}c, словарь={dict_time:.6f}c")

    return results


def analyze_complexity():
    """Анализ вычислительной сложности."""
    return {
        'generate_tuple': 'O(n)',
        'remove_value': 'O(n)',
        'generate_char_dict': 'O(n)',
        'swap_dict': 'O(n)',
        'calculate_variance': 'O(n)',
        'sum_dict_values': 'O(n)'
    }


# демонстрация и анализ результатов тестирования
def visualize_results(results):
    """Визуализация результатов тестирования."""
    sizes = [r['size'] for r in results]
    tuple_times = [r['tuple_time'] for r in results]
    dict_times = [r['dict_time'] for r in results]

    plt.figure(figsize=(10, 5))
    plt.plot(sizes, tuple_times, label='Операции с кортежем')
    plt.plot(sizes, dict_times, label='Операции со словарем')
    plt.xlabel('Размер данных')
    plt.ylabel('Время выполнения (сек)')
    plt.title('Сравнение времени выполнения операций')
    plt.legend()
    plt.grid()
    plt.savefig('performance_comparison.png')
    plt.show()


def generate_report(results, complexity):
    """Генерация отчета о тестировании."""
    report = []
    report.append("=" * 60)
    report.append("{:^60}".format("ОТЧЕТ О ТЕСТИРОВАНИИ ОПЕРАЦИЙ С КОРТЕЖАМИ И СЛОВАРЯМИ"))
    report.append("=" * 60)

    report.append("\nРЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ:")
    report.append("-" * 60)
    report.append("{:>10} | {:>12} | {:>12} | {:>12} | {:>12} | {:>12} | {:>12}".format(
        "Размер", "Время кортежа", "Размер кортежа", "Время словаря", "Размер словаря", "Дисперсия", "Сумма слов."))

    for res in results:
        report.append("{:10} | {:12.6f} | {:12} | {:12.6f} | {:12} | {:12.2f} | {:12}".format(
            res['size'], res['tuple_time'], res['tuple_size'],
            res['dict_time'], res['dict_size'], res['variance'], res['dict_sum']))

    report.append("\nАНАЛИЗ ВЫЧИСЛИТЕЛЬНОЙ СЛОЖНОСТИ:")
    report.append("-" * 60)
    for op, comp in complexity.items():
        report.append(f"{op:20}: {comp}")
    return "\n".join(report)


# Основная программа
if __name__ == "__main__":
    # Параметры тестирования
    test_sizes = [10, 26, 50, 62]

    try:
        print("Начало тестирования...")
        test_results = test_operations(test_sizes)
        complexity_analysis = analyze_complexity()
        report = generate_report(test_results, complexity_analysis)

        print("\n" + "=" * 60)
        print(report)
        visualize_results(test_results)

        with open('test_report.txt', 'w', encoding='utf-8') as f:
            f.write(report)
        print("\nОтчет сохранен в файл 'test_report.txt'")
        print("График сохранен в файл 'performance_comparison.png'")
    except ValueError as e:
        print(f"Ошибка: {e}")
        print("Пожалуйста, укажите корректные параметры тестирования")