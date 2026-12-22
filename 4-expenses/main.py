user_input = (
    input(
        'Введите строку формата "<руб> руб <коп> коп"\nИли строку формата без копеек "<руб> руб"\nпример: 100 руб 10 коп\n'
    )
    .lower()
    .strip()
    .split()
)

if len(user_input) == 2:
    rub_value, rub_unit = user_input
    kop_value = "00"

    if rub_unit != "руб":
        print("Некорректный формат суммы")
        exit()

elif len(user_input) == 4:
    rub_value, rub_unit, kop_value, kop_unit = user_input

    if rub_unit != "руб" or kop_unit != "коп":
        print("Некорректный формат суммы")
        exit()

else:
    print("Некорректный формат суммы")
    exit()


if len(kop_value) > 2:
    print("Некорректный формат суммы")
    exit()

if not rub_value.isnumeric() or not kop_value.isnumeric():
    print("Некорректный формат суммы")
    exit()


result = f"{int(rub_value)}.{int(kop_value):02d} ₽"

print(result)
