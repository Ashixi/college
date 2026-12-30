# ПР №6: Оркестрація контейнерів за допомогою Kubernetes

- **Студент:** Шумко Андрій Сергійович (З-41, №39, Варіант 9)
- **Завдання варіанта 9:** Створення Deployment з образом `nginx:alpine` та оновлення образу на `httpd:alpine` командою `kubectl set image`.

## Основні команди
```bash
kubectl apply -f deployment.yaml
kubectl get deployments
kubectl get pods
kubectl set image deployment/web-app-shumko web=httpd:alpine
kubectl rollout status deployment/web-app-shumko
kubectl get pods
```
