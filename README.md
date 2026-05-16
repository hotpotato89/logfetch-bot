# LogFetch Bot

Telegram-бот для проверки статуса API. Первый опыт с aiogram.

## Что умеет

/status user-center — проверяет healthcheck User Center
/status kill-center — проверяет healthcheck Kill Center

## Запуск

pip install -r requirements.txt
echo "BOT_TOKEN=твой_токен" > .env
python main.py

или через Docker:

docker-compose up --build

## Статус проекта

Проект учебный, не развивается дальше. Цель (первый опыт с aiogram) достигнута.

**Причины остановки:**
- Telegram API в РФ требует VPN (это усложняет запуск и требует доп. инфраструктуры)
- Локальное оборудование (Intel Celeron N5095) не тянет одновременную работу Docker, VPN и IDE
- Бесплатный Render использует холодный старт → первый запрос может уходить в таймаут
- Kill Center (старый проект) не имеет эндпоинта /health, поэтому всегда возвращает 404

Код бота рабочий, но в текущих условиях его запуск и отладка требуют больше ресурсов, чем планировалось.

## Технологии

Python, aiogram, aiohttp, Docker