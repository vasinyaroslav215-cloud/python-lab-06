import math

def _validate(value) -> None:
    """Рекурсивная проверка допустимости структуры и значений.

    Базовый случай: value — лист (int, float, bool, str, None).
    Шаг рекурсии: переход к элементам списка или значениям словаря
    (глубина вложенности уменьшается на 1).
    """
    t = type(value)

    if t in (int, float):
        if not math.isfinite(value):
            raise ValueError(f"Число должно быть конечным: {value!r}")
        return

    if t in (bool, str) or value is None:
        return

    if t is list:
        for item in value:
            _validate(item)
        return

    if t is dict:
        for key, val in value.items():
            if type(key) is not str:
                raise TypeError(
                    f"Ключ словаря должен быть строкой, получено: {type(key).__name__}"
                )
            _validate(val)
        return

    raise TypeError(f"Недопустимый тип значения: {t.__name__}")

def deep_equal(a, b) -> bool:
    """Рекурсивно сравнивает a и b с точным совпадением типов.

    Базовые случаи:
      1. Типы a и b различаются -> False (например, 1 и True, 1 и 1.0).
      2. Оба аргумента — листья (числа, str, bool, None) -> сравнение a == b.
      3. Пустые коллекции одного типа -> True (проверяется через длины/ключи).
      4. Разные длины списков/словарей или разный набор ключей -> False.

    Шаг рекурсии:
      Переход к сравнению дочерних элементов списка (по индексам) или
      значений словаря по общим ключам. Глубина структуры уменьшается на 1.
    """
    _validate(a)
    _validate(b)

    ta, tb = type(a), type(b)

    if ta is not tb:
        return False

    if ta in (int, float, bool, str) or a is None:
        return a == b

    if ta is list:
        if len(a) != len(b):
            return False
        for i in range(len(a)):
            if not deep_equal(a[i], b[i]):
                return False
        return True

    if ta is dict:
        if len(a) != len(b):
            return False
        if a.keys() != b.keys():
            return False
        for key in a:
            if not deep_equal(a[key], b[key]):
                return False
        return True

    return False

def main() -> None:
    """Демонстрация прямых вызовов deep_equal и обработки ошибок."""
    print("=== Тест 1: Пустые коллекции ===")
    print("deep_equal([], []) ->", deep_equal([], []))
    print("deep_equal({}, {}) ->", deep_equal({}, {}))
    print("deep_equal([], {}) ->", deep_equal([], {}))

    print("\n=== Тест 2: Точность типов (1 vs True, 1 vs 1.0) ===")
    print("deep_equal(1, True) ->", deep_equal(1, True))
    print("deep_equal(0, False) ->", deep_equal(0, False))
    print("deep_equal(1, 1.0) ->", deep_equal(1, 1.0))
    print("deep_equal(True, True) ->", deep_equal(True, True))

    print("\n=== Тест 3: Списки и порядок элементов ===")
    print("deep_equal([1, 2, 3], [1, 2, 3]) ->", deep_equal([1, 2, 3], [1, 2, 3]))
    print("deep_equal([1, 2, 3], [3, 2, 1]) ->", deep_equal([1, 2, 3], [3, 2, 1]))
    print("deep_equal([[1, None], [2.5]], [[1, None], [2.5]]) ->",
          deep_equal([[1, None], [2.5]], [[1, None], [2.5]]))

    print("\n=== Тест 4: Словари и независимость от порядка ключей ===")
    d1 = {"a": 1, "b": [True, {"c": None}]}
    d2 = {"b": [True, {"c": None}], "a": 1}
    d3 = {"a": 1, "b": [1, {"c": None}]}  # True vs 1 внутри
    print("d1 == d2 (разный порядок ключей):", deep_equal(d1, d2))
    print("d1 == d3 (True vs 1 внутри):", deep_equal(d1, d3))

    print("\n=== Тест 5: Смешанные вложенные структуры ===")
    x = {"users": [{"name": "Alice", "scores": [10, 20.5]}, "guest"]}
    y = {"users": [{"scores": [10, 20.5], "name": "Alice"}, "guest"]}
    print("Глубокая структура (ключи в разном порядке):", deep_equal(x, y))

    print("\n=== Тест 6: Ошибки типа (TypeError) ===")
    for bad_val in ((1, 2), {1, 2}, 1 + 2j, {"ok": (1,)}):
        try:
            deep_equal(bad_val, bad_val)
        except TypeError as exc:
            print(f"TypeError для {bad_val!r}: {exc}")

    print("\n=== Тест 7: Недопустимые числовые значения (ValueError) ===")
    for bad_num in (float("inf"), float("-inf"), float("nan")):
        try:
            deep_equal(bad_num, bad_num)
        except ValueError as exc:
            print(f"ValueError для {bad_num!r}: {exc}")

    print("\n=== Тест 8: Нестроковый ключ словаря (TypeError) ===")
    try:
        deep_equal({1: "a"}, {1: "a"})
    except TypeError as exc:
        print(f"TypeError для словаря с ключом int: {exc}")
if __name__ == "__main__":
    main()