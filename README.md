# LogFetch Bot

Telegram-бот для проверки статуса API. Первый опыт с aiogram.

## Что умеет

/status user-center — проверяет healthcheck User Center
/status kill-center — проверяет healthcheck Kill Center

## Запуск

# Локально
pip install -r requirements.txt
echo "BOT_TOKEN=твой_токен" > .env
python main.py

# Через Docker
docker-compose up --build

## Статус проекта

Проект завершён в рамках ознакомления с aiogram.

Причины остановки:
- Для стабильной работы с Telegram API требуется VPN (выходит за рамки учебной задачи)
- Ограничения локального оборудования (Intel Celeron N5095) — Docker + VPN создают избыточную нагрузку
- Холодный старт Render: первый запрос к API может уходить в таймаут
- Отсутствие эндпоинта `/health` в Kill Center (старый проект, API возвращает 404)
- Цель (первый опыт с aiogram) достигнута

Код рабочий, но не развивается дальше.

## Использованные технологии

Python, aiogram, aiohttp, Docker