#!/usr/bin/env python3


 
# Скрипт рахує кількість записів різних рівнів (INFO, ERROR, DEBUG, WARNING)
# і може показати всі записи конкретного рівня.
#
# Використання:
#   python main.py logs.txt
#   python main.py logs.txt error/warning/info/debug

# 

import sys


# розбираємо один рядок логу
def parse_log_line(line):
    parts = line.strip().split(maxsplit=3)
    if len(parts) < 4:
        return None
    date, time, level, message = parts
    return {"date": date, "time": time, "level": level, "message": message}


# читаємо всі рядки з файлу
def load_logs(file_path):
    logs = []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                log = parse_log_line(line)
                if log:
                    logs.append(log)
    except FileNotFoundError:
        print("Помилка: файл не знайдено:", file_path)
        return []
    except PermissionError:
        print("Помилка: немає доступу до файлу:", file_path)
        return []
    return logs


# фільтруємо логи за рівнем (info, error, debug, warning)
def filter_logs_by_level(logs, level):
    level = level.upper()
    return [log for log in logs if log["level"].upper() == level]


# рахуємо кількість записів кожного рівня
def count_logs_by_level(logs):
    counts = {"INFO": 0, "DEBUG": 0, "ERROR": 0, "WARNING": 0}
    for log in logs:
        lvl = log["level"].upper()
        if lvl in counts:
            counts[lvl] += 1
        else:
            counts[lvl] = 1
    return counts


# показуємо таблицю з підсумками
def display_log_counts(counts):
    print("Рівень логування | Кількість")
    print("-----------------|----------")
    for level in ("INFO", "DEBUG", "ERROR", "WARNING"):
        print(f"{level:<16}| {counts.get(level, 0)}")


def main():
    # перевіряємо аргументи командного рядка
    if len(sys.argv) < 2:
        print("Використання: python main.py <шлях_до_файлу> [рівень]")
        return

    file_path = sys.argv[1]
    level = sys.argv[2] if len(sys.argv) > 2 else None

    logs = load_logs(file_path)
    if not logs:
        return

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    # якщо користувач вказав рівень — показуємо ці записи
    if level:
        selected = filter_logs_by_level(logs, level)
        print(f"\nДеталі логів для рівня '{level.upper()}':")
        if selected:
            for log in selected:
                print(f"{log['date']} {log['time']} - {log['message']}")
        else:
            print("Немає записів цього рівня.")


if __name__ == "__main__":
    main()
