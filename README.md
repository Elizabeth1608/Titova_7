# Лабораторная работа 7: Фоновые задачи, WebSockets и асинхронность в FastAPI

**Студент:** Титова Е.В МОА-241

## Задание 1. Подготовительный этап

### Что сделано:
- Создан проект `Titova_7`, инициализирован git.
- Настроено виртуальное окружение и зависимости через `uv`.
- Создана структура `app/` с модулями и роутерами.
- Приложение запущено, проверен эндпоинт `/tasks/ping`.

### Проверка работы:
![Swagger UI](screenshots/swagger.png) 

## Задание 2. Фоновые задачи (BackgroundTasks)

### Что сделано:
- Создан эндпоинт `POST /notify/email`, который принимает `email` и `message`.
- Имитация отправки email выполняется в фоне с помощью `BackgroundTasks`.
- API отвечает мгновенно, не дожидаясь завершения отправки.

### Проверка работы:
1. Запрос через Swagger UI:

![Swagger Email Request](screenshots/swagger_email_request.png)

2. Лог в терминале:

![Terminal Email Log](screenshots/terminal_email_log.png)
