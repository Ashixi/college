# ПР №5: Контейнеризація додатків за допомогою Docker

- **Студент:** Шумко Андрій Сергійович (З-41, №39, Варіант 9)
- **Задача:** Калькулятор витрат на подорож (`travel_calc.py`)

## Команди збірки та запуску
```bash
docker build -t travel-calc-v9 .
docker run --rm --name travel-v9 travel-calc-v9
docker run --rm -e DAYS=7 -e HOTEL_PER_DAY=1600 -e TRANSPORT=2200 travel-calc-v9
```
