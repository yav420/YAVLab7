```markdown
# Лабораторная работа №7: Фоновые задачи, WebSockets и асинхронность в FastAPI
---

## 📜 История коммитов и скриншоты

### 1. `init: базовое FastAPI приложение`
```bash
git commit -m "init: базовое FastAPI приложение"
```
![img.png](img.png)

### 2. `feat: добавлен фоновая отправка email через BackgroundTasks`
```bash
git commit -m "feat: добавлен фоновая отправка email через BackgroundTasks"
```
![img_1.png](img_1.png)
![img_2.png](img_2.png)

### 3. `feat: добавлена длительная задача с опросом статуса`
```bash
git commit -m "feat: добавлена длительная задача с опросом статуса"
```
![img_3.png](img_3.png)
![img_4.png](img_4.png)
### 4. `feat: запуск синхронного CPU-bound кода через asyncio.to_thread`
```bash
git commit -m "feat: запуск синхронного CPU-bound кода через asyncio.to_thread"
```
![img_5.png](img_5.png)

### 5. `feat: добавлен WebSocket для real-time статуса задачи`
```bash
git commit -m "feat: добавлен WebSocket для real-time статуса задачи"
```
![img_6.png](img_6.png)

### 6. Самостоятельная работа

#### 6.1 Очередь задач
```bash
git commit -m "feat: добавлена очередь задач с asyncio.Queue"
```
![img_7.png](img_7.png)

#### 6.2 Callback-уведомления
```bash
git commit -m "feat: добавлены callback-уведомления с повторными попытками"
```
![img_8.png](img_8.png)
![img_9.png](img_9.png)

#### 6.3 Логирование
```bash
git commit -m "feat: добавлено логирование всех операций"
```
![img_10.png](img_10.png)
![img_11.png](img_11.png)

### 7. Финальный отчёт
```bash
git commit -m "docs: добавлен отчёт по лабораторной работе"
```

---
> Зависимости: `uv`. Проверка: Swagger UI, curl, WebSocket-клиент. Все этапы зафиксированы линейной историей коммитов.
