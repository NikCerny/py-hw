user_choice = 0
expenses: list[float] = []


def get_total(_expenses: list[float]) -> float:
    return sum(_expenses)


def get_average(_expenses: list[float]) -> float:
    return get_total(_expenses) / len(_expenses) if _expenses else 0.0


def print_all_expenses(_expenses: list[float]) -> None:
    print(f"{_expenses}")


def print_report(_expenses: list[float]) -> None:
    print("--------Итого--------")
    print("Все расходы: ", end="")
    print_all_expenses(_expenses)
    print(f"Сумма всех расходов: {get_total(_expenses)}")
    print(f"Средний расход: {get_average(_expenses):.2f}")
    print("")


def add_expense(_expenses: list[float], _value: float):
    if _value > 0:
        _expenses.append(_value)


def delete_expense(_expenses: list[float], _index: int) -> None:
    if 0 <= _index < len(_expenses):
        del _expenses[_index]


while True:
    print("1 Добавить расход")
    print("2 Показать все расходы")
    print("3 Удалить расход по индексу")
    print("4 Вывести отчёт")
    print("5 Выход")
    user_choice = input("Введите опцию\n")
    match user_choice:
        case "1":
            value = float(input("Введите сумму расхода\n"))
            add_expense(expenses, value)
        case "2":
            print_all_expenses(expenses)
        case "3":
            index = int(input("Введите индекс расхода (с нуля)\n"))
            delete_expense(expenses, index)
        case "4":
            print_report(expenses)
        case "5":
            break
        case _:
            pass
