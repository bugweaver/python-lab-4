from collections.abc import Callable
from typing import cast

import typer

from algoritms.benchmark import run_benchmark
from algoritms.functions import (
    fibonacci_iterative,
    fibonacci_recursive,
    insertion_sort,
    merge_sort,
)
from algoritms.stack import Stack


def benchmark() -> None:
    typer.echo("Запуск benchmark...")

    run_benchmark()

    typer.echo("Результаты сохранены в benchmark.csv")


fibonacci_algoritms = {
    1: fibonacci_iterative,
    2: fibonacci_recursive,
}


def fibonacci() -> None:
    typer.echo(
        message="""
========== Какой алгоритм использовать? ==========

1. Итеративный
2. Рекурсивный
0. Назад
"""
    )
    choice = cast(int, typer.prompt("Выберите алгоритм", type=int))

    if choice == 0:
        return

    algoritm = fibonacci_algoritms.get(choice)

    if algoritm is None:
        typer.echo(message="Неизвестная команда!")
        return

    n = cast(int, typer.prompt("Введите число", type=int))

    typer.echo(algoritm(n))


def insertion() -> None:
    raw = cast(str, typer.prompt("Введите элементы массива через пробел", type=str))
    lst = [int(x) for x in raw.split()]

    typer.echo(message=insertion_sort(lst))


def merge_s() -> None:
    raw = cast(str, typer.prompt("Введите элементы массива через пробел", type=str))
    lst = [int(x) for x in raw.split()]

    typer.echo(message=merge_sort(lst))


stack = Stack()

stack_actions: dict[int, Callable[[Stack], int | bool]] = {
    2: Stack.pop,
    3: Stack.peek,
    4: Stack.__len__,
    5: Stack.__bool__,
}


def st() -> None:
    while True:
        typer.echo(
            message="""
========== Что делаем? ==========

1. Добавить элемент
2. Извлечь элемент
3. Узнать верхний элемент
4. Узнать количество элементов
5. Проверить, непустой ли стек
0. Назад
"""
        )

        choice = cast(int, typer.prompt("Выберите действие", type=int))

        if choice == 0:
            return

        if choice == 1:
            el = cast(int, typer.prompt("Введите элемент", type=int))
            stack.push(value=el)
            continue

        act = stack_actions.get(choice)

        if act is None:
            typer.echo(message="Неизвестная команда!")
            continue

        try:
            typer.echo(act(stack))
        except IndexError:
            typer.echo(message="Стек пуст!")


def exit_app() -> None:
    typer.echo(message="До свидания!")
    raise typer.Exit()


actions = {
    1: fibonacci,
    2: insertion,
    3: merge_s,
    4: st,
    5: benchmark,
    0: exit_app,
}
