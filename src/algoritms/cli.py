from typing import cast

import typer

from algoritms.cli_prompts import actions

app = typer.Typer(
    help="Алгоритмический мини-пакет",
    add_completion=False
)

@app.callback(invoke_without_command=True)
def menu() -> None:
    while True:
        typer.echo(
            message="""
========== Алгоритмический мини-пакет ==========

1. Фибоначчи
2. Сортировка вставками
3. Сортировка слиянием
4. Стэк
5. Бэнчмарк
0. Выход
"""
        )
        choice: int = cast(int, typer.prompt("Выберите действие", type=int))
        action = actions.get(choice)

        if action is None:
            typer.echo(message="Неизвестная команда!")
            continue

        action()
