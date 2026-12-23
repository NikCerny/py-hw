CHOICES = 1, 2, 3, 4, 5
user_choice = 0

while True:
    print("1 Добавить расход")
    print("2 Показать все расходы")
    print("3 Показать сумму и средний расход")
    print("4 Удалить расход по номеру")
    print("5 Выход")
    user_choice = int(input("Введите опцию\n"))
    if user_choice == 5:
        break