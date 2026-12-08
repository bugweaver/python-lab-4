def validate_fibonacci_input(n: int) -> None:
    if type(n) is not int:
        raise TypeError("Аргумент должен быть целым числом")

    if n < 0:
        raise ValueError("Аргумент не может быть отрицательным")


def fibonacci_iterative(n: int) -> int:
    validate_fibonacci_input(n)

    a = 0
    b = 1

    for _ in range(n):
        a, b = b, a + b

    return a


def fibonacci_recursive(n: int) -> int:
    validate_fibonacci_input(n)

    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def validate_list(lst: list[int]) -> None:
    if type(lst) is not list:
        raise TypeError("Ожидается список")

    if any(type(x) is not int for x in lst):
        raise TypeError("Элементы должны быть целыми числами")


def insertion_sort(lst: list[int]) -> list[int]:
    validate_list(lst)

    new_list = lst.copy()

    for i in range(1, len(new_list)):
        current = new_list[i]
        j = i - 1

        while j >= 0 and new_list[j] > current:
            new_list[j + 1] = new_list[j]
            j -= 1

        new_list[j + 1] = current

    return new_list


def merge_sort(lst: list[int]) -> list[int]:
    validate_list(lst)

    if len(lst) <= 1:
        return lst.copy()

    mid = len(lst) // 2

    a = merge_sort(lst[:mid])
    b = merge_sort(lst[mid:])

    result: list[int] = []

    i = 0
    j = 0

    while i < len(a) and j < len(b):
        if a[i] > b[j]:
            result.append(b[j])
            j += 1
        else:
            result.append(a[i])
            i += 1

    result.extend(a[i:])
    result.extend(b[j:])

    return result
