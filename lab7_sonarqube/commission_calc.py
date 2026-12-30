"""Калькулятор комісії за тарифами (Варіант 9, Шумко А. С.) — чиста версія після рефакторингу."""

TARIFF_RATES = {
    "standard": (0.025, 10.0),
    "business": (0.015, 25.0),
    "vip": (0.008, 0.0),
}
LARGE_AMOUNT_THRESHOLD = 10_000.0
LARGE_AMOUNT_DISCOUNT = 0.85


def calculate_commission(amount: float, tariff: str, is_urgent: bool = False) -> float:
    """Обчислює комісію за тарифом без дублювання та зайвої вкладеності."""
    if amount <= 0:
        raise ValueError("Сума має бути додатною")
    if tariff not in TARIFF_RATES:
        raise ValueError(f"Невідомий тариф: {tariff}")

    rate, fixed_fee = TARIFF_RATES[tariff]
    commission = amount * rate + fixed_fee
    if amount >= LARGE_AMOUNT_THRESHOLD:
        commission *= LARGE_AMOUNT_DISCOUNT
    if is_urgent:
        commission += 50.0
    return round(commission, 2)


if __name__ == "__main__":
    print("Standard 5000:", calculate_commission(5000, "standard"))
    print("VIP 15000 urgent:", calculate_commission(15000, "vip", is_urgent=True))
