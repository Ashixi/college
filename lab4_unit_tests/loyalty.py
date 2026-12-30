"""Модуль нарахування бонусних балів лояльності (Варіант 9, Шумко А. С.)."""


def loyalty_points(amount: float, is_member: bool) -> int:
    """Повертає 1 бал за кожні повні 20 грн; учасник отримує x2.

    При amount < 0 генерує ValueError.
    """
    if amount < 0:
        raise ValueError("Сума покупки не може бути від'ємною")
    points = int(amount // 20)
    if is_member:
        points *= 2
    return points
