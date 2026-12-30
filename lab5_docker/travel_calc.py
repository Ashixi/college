import os


def main() -> None:
    days = int(os.getenv("DAYS", "5"))
    hotel_per_day = float(os.getenv("HOTEL_PER_DAY", "1400"))
    food_per_day = float(os.getenv("FOOD_PER_DAY", "650"))
    transport = float(os.getenv("TRANSPORT", "1800"))
    extras = float(os.getenv("EXTRAS", "900"))

    hotel_total = days * hotel_per_day
    food_total = days * food_per_day
    grand_total = hotel_total + food_total + transport + extras

    print("=" * 46)
    print("  Калькулятор витрат на подорож (Варіант 9)")
    print("  Студент: Шумко А. С. | Група З-41")
    print("=" * 46)
    print(f"Тривалість подорожі : {days} дн.")
    print(f"Проживання          : {hotel_total:.2f} грн ({hotel_per_day:.2f}/день)")
    print(f"Харчування          : {food_total:.2f} грн ({food_per_day:.2f}/день)")
    print(f"Транспорт           : {transport:.2f} грн")
    print(f"Додаткові витрати   : {extras:.2f} грн")
    print("-" * 46)
    print(f"РАЗОМ               : {grand_total:.2f} грн")
    print("=" * 46)


if __name__ == "__main__":
    main()
