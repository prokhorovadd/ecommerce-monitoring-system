# Ecommerce Monitoring System

Система мониторинга событий на ecommerce-платформе в реальном времени с использованием RabbitMQ, ClickHouse и Grafana.

## 📋 О проекте

Проект предназначен для сбора, хранения и визуализации пользовательских событий интернет-магазина. Система обрабатывает просмотры товаров, добавления в корзину, покупки и ошибки, предоставляя аналитику в режиме реального времени.

## 📦 Архитектура 

Generator → RabbitMQ → Consumer → ClickHouse → Grafana


### Компоненты системы:

| Компонент | Описание |
|-----------|----------|
| **Generator** | Генерирует имитацию пользовательских событий (просмотры, добавления в корзину, покупки, ошибки) |
| **RabbitMQ** | Брокер сообщений, обеспечивающий очередь событий |
| **Consumer** | Читает события из RabbitMQ и записывает их в ClickHouse |
| **ClickHouse** | Колоночная СУБД для аналитики в реальном времени |
| **Grafana** | Визуализация данных и интерактивные дашборды |

## 📊 Дашборды

| Дашборд | Описание |
|---------|----------|
| **Events Over Time** | Динамика количества событий по времени |
| **Top Products** | Топ-10 товаров по количеству покупок |
| **Conversion Funnel** | Воронка конверсии: просмотры → корзина → покупки |
| **Events by Region / Device** | Распределение событий по географическим регионам и типам устройств |
| **Revenue & Avg Check** | Общая выручка и средний чек |
| **Real Conversion Rate** | Доля пользователей, совершивших покупку |
| **Error Rate** | Количество и процент ошибок |
| **Anomalies** | Обнаружение аномалий: резкие падения трафика и необычные события |

## 🛠 Технологический стек

- [![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
- [![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
- [![RabbitMQ](https://img.shields.io/badge/RabbitMQ-FF6600?style=for-the-badge&logo=rabbitmq&logoColor=white)](https://www.rabbitmq.com/)
- [![ClickHouse](https://img.shields.io/badge/ClickHouse-46A2F1?style=for-the-badge&logo=clickhouse&logoColor=white)](https://clickhouse.com/)
- [![Grafana](https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white)](https://grafana.com/)
- [![Faker](https://img.shields.io/badge/Faker-2B5B84?style=for-the-badge&logo=faker&logoColor=white)](https://faker.readthedocs.io/)

## ✨ Особенности

- ✅ **Автоматическое создание таблиц** — инициализация схемы ClickHouse при запуске
- ✅ **Healthcheck** — мониторинг состояния всех сервисов
- ✅ **Полная контейнеризация** — все компоненты запускаются через Docker Compose
- ✅ **Реалистичная симуляция** — генерация событий с различными весами для разных типов, устройств и регионов
- ✅ **Гибкая настройка** — возможность кастомизации параметров генерации

## 🚀 Быстрый старт

### Предварительные требования

- Docker и Docker Compose
- Python 3.11 (для локальной разработки)

### Установка и запуск

```bash
# Клонирование репозитория
git clone https://github.com/yourusername/ecommerce-monitoring.git
cd ecommerce-monitoring

# Запуск всех сервисов
docker-compose up -d

# Просмотр логов
docker-compose logs -f
