import sys

def display_help() -> None:
    """Выводит справку по доступным командам."""
    print("Доступные команды:")
    print("  add — добавить новую запись о приборе")
    print("  list — вывести все записи с номерами")
    print("  select <название прибора> — найти приборы по названию")
    print("  help — показать эту справку")
    print("  exit — выйти из программы")

def read_record() -> dict | None:
    """Ввод и проверка одной записи.

    Возвращает словарь с полями device, room, price или None при ошибке.
    """
    device = input("Введите название прибора: ").strip()
    if not device:
        print("Ошибка: название прибора не может быть пустым.")
        return None

    room = input("Введите помещение: ").strip()
    if not room:
        print("Ошибка: помещение не может быть пустым.")
        return None

    price_str = input("Введите стоимость (в копейках): ").strip()
    if not price_str:
        print("Ошибка: стоимость не может быть пустой.")
        return None

    try:
        price = int(price_str)
    except ValueError:
        print("Ошибка: стоимость должна быть целым числом.")
        return None

    if price < 0:
        print("Ошибка: стоимость не может быть отрицательной.")
        return None

    return {
        "device": device,
        "room": room,
        "price": price,
    }

def sort_records(records: list[dict]) -> list[dict]:
    """Возвращает новый список, отсортированный по помещению (room).

    Сортировка лексикографическая (по кодам Unicode), как требуется в задании.
    Исходный список не изменяется.
    """
    return sorted(records, key=lambda record: record["room"])


def select_records(records: list[dict], query: str) -> list[dict]:
    """Возвращает новый список записей, у которых название прибора (device)
    точно совпадает с query.

    Многословное название прибора рассматривается целиком.
    """
    return [record for record in records if record["device"] == query]


def display_records(records: list[dict]) -> None:
    """Отображает набор записей или сообщение о пустом результате."""
    if not records:
        print("Записи не найдены.")
        return

    for i, record in enumerate(records, start=1):
        print(f"{i}. Прибор: {record['device']}, "
              f"Помещение: {record['room']}, "
              f"Стоимость: {record['price']} коп.")


def main() -> None:
    """Основная функция: управление командами."""
    records: list[dict] = []
    print("Программа управления списком приборов. Введите 'help' для справки.")
    display_help()

    while True:
        try:
            line = input("\n> ").strip()
        except EOFError:
            print("\nЗавершение работы.")
            break

        if not line:
            continue
        parts = line.split(maxsplit=1)
        command = parts[0].lower()

        if command == "exit":
            print("До свидания!")
            break

        elif command == "help":
            display_help()

        elif command == "add":
            new_record = read_record()
            if new_record is not None:
                records.append(new_record)
                print("Запись успешно добавлена.")

        elif command == "list":
            
            sorted_records = sort_records(records)
            display_records(sorted_records)

        elif command == "select":
        
            if len(parts) < 2 or not parts[1].strip():
                print("Ошибка: укажите название прибора для поиска.")
                continue

            query = parts[1].strip()
            found = select_records(records, query)
            display_records(found)

        else:
            print(f"Неизвестная команда: {command}. Введите 'help' для справки.")

if __name__ == "__main__":
    main()