import math

MAX_ABS_VALUE = 10 ** 6

def merge_dicts(*args) -> dict:
    """Объединяет словари из позиционных аргументов.

    - Не-словари игнорируются.
    - При совпадении ключа сохраняется наибольшее значение.
    - Порядок ключей соответствует первому появлению.
    - Без словарей возвращает {}.
    - Некорректный тип значения (не int/float или bool) -> TypeError.
    - Не конечное значение или |value| > 10**6 -> ValueError.
    """
    result = {}

    for item in args:
        if not isinstance(item, dict):
            continue

        for key, value in item.items():
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError(
                    f"Значение ключа {key!r} должно быть int или float, "
                    f"получено {type(value).__name__}"
                )

            # Проверка конечности (для float: nan, inf, -inf недопустимы) и границ
            if not math.isfinite(value) or abs(value) > MAX_ABS_VALUE:
                raise ValueError(
                    f"Недопустимое числовое значение для ключа {key!r}: {value}"
                )

            if key not in result:
                result[key] = value
            elif value > result[key]:
                result[key] = value

    return result
def main() -> None:
    """Демонстрация работы функции на прямых вызовах и обработка ошибок."""
    print("=== Тест 1: Пустой вход ===")
    print("merge_dicts() ->", merge_dicts())

    print("\n=== Тест 2: Пример из условия ===")
    res2 = merge_dicts({"a": 1}, {"a": 3, "b": 2})
    print('merge_dicts({"a": 1}, {"a": 3, "b": 2}) ->', res2)

    print("\n=== Тест 3: Порядок ключей, отрицательные и дробные значения ===")
    res3 = merge_dicts(
        {"x": -5, "y": 1.5},
        {"z": 10, "x": -2, "y": 2.25},
        {"z": 0}
    )
    print("Результат:", res3)
    print("Порядок ключей:", list(res3.keys()))

    print("\n=== Тест 4: Игнорирование не-словарей ===")
    res4 = merge_dicts(123, "строка", None, [1, 2], {"k": 7}, 3.14, {"k": 5, "m": -1})
    print("Результат:", res4)

    print("\n=== Тест 5: Ошибки типов (TypeError) ===")
    for bad_arg in ({"a": "10"}, {"a": True}, {"a": None}, {"a": [1]}):
        try:
            merge_dicts(bad_arg)
        except TypeError as exc:
            print(f"Перехвачен TypeError для {bad_arg}: {exc}")

    print("\n=== Тест 6: Недопустимые значения (ValueError) ===")
    for bad_arg in (
        {"a": 10**6 + 1},
        {"a": -10**6 - 1},
        {"a": float("inf")},
        {"a": float("nan")},
    ):
        try:
            merge_dicts(bad_arg)
        except ValueError as exc:
            print(f"Перехвачен ValueError для {bad_arg}: {exc}")

    print("\n=== Тест 7: Граничные допустимые значения ===")
    res7 = merge_dicts({"max": 10**6}, {"min": -10**6}, {"zero": 0})
    print("Результат:", res7)


if __name__ == "__main__":
    main()