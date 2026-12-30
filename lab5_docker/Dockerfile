FROM python:3.11-slim

WORKDIR /app
COPY travel_calc.py .

ENV DAYS=5 \
    HOTEL_PER_DAY=1400 \
    FOOD_PER_DAY=650 \
    TRANSPORT=1800 \
    EXTRAS=900

CMD ["python", "travel_calc.py"]
