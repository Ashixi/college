# ПР №7: Статичний аналіз коду за допомогою SonarQube

- **Студент:** Шумко Андрій Сергійович (З-41, №39, Варіант 9)
- **Проєкт:** Калькулятор комісії за різними тарифами (`commission_calc.py`)

## Запуск SonarQube у Docker та аналіз
```bash
docker run -d --name sonarqube -p 9000:9000 sonarqube:community
sonar-scanner -Dsonar.projectKey=variant-9-shumko -Dsonar.sources=. -Dsonar.host.url=http://localhost:9000 -Dsonar.token=YOUR_TOKEN
```
