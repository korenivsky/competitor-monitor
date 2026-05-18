# 🔍 Мониторинг конкурентов — AI Ассистент

Приложение для анализа конкурентной среды с поддержкой мультимодальности: текст, изображения, парсинг сайтов. Доступно как веб-интерфейс и нативное desktop-приложение.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-purple.svg)
![PyQt6](https://img.shields.io/badge/Desktop-PyQt6-green.svg)

## 📋 Возможности

- **Анализ текста** — сильные/слабые стороны, УТП, рекомендации, уровень угрозы конкурента (0–10)
- **Анализ изображений** — баннеры, скриншоты, упаковка; оценка визуального стиля и потенциал для анимации (0–10)
- **Парсинг сайтов** — автоматическое извлечение контента через Selenium Chrome + AI-анализ скриншота
- **История** — последние 10 запросов с типом, кратким описанием и временем
- **Desktop-приложение** — нативный PyQt6 клиент (macOS `.dmg`, Windows `.exe`)

## 🚀 Быстрый старт

### 1. Установка зависимостей

```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate
# Windows
venv\Scripts\activate

pip install -r requirements.txt
```

### 2. Настройка окружения

Создайте `.env` в корне проекта (шаблон — `env.example.txt`):

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o-mini
OPENAI_VISION_MODEL=gpt-4o-mini
```

### 3. Запуск сервера

```bash
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

Веб-интерфейс: http://localhost:8000  
Swagger UI: http://localhost:8000/docs

## 🖥️ Desktop-приложение

Desktop-клиент подключается к запущенному backend-серверу.

### Сборка

```bash
# Установите зависимости desktop
pip install -r desktop/requirements.txt

# macOS — создаёт .app и .dmg
python desktop/build.py

# Windows — создаёт .exe
python desktop/build.py
```

Артефакты появятся в `desktop/dist/`.

### Требования для парсинга

Парсинг сайтов использует Selenium с headless Chrome. Необходим установленный [Google Chrome](https://www.google.com/chrome/).

## 📁 Структура проекта

```
competitor-monitor/
├── backend/
│   ├── main.py                  # FastAPI приложение, все эндпоинты
│   ├── config.py                # Настройки (env-переменные)
│   ├── models/
│   │   └── schemas.py           # Pydantic модели запросов и ответов
│   └── services/
│       ├── openai_service.py    # Интеграция с OpenAI API
│       ├── parser_service.py    # Selenium-парсинг веб-страниц
│       └── history_service.py   # Хранение истории (history.json)
├── frontend/
│   ├── index.html               # SPA-интерфейс
│   ├── styles.css               # Тёмная тема
│   └── app.js                   # Логика и рендеринг результатов
├── desktop/
│   ├── main.py                  # PyQt6 desktop-приложение
│   ├── api_client.py            # HTTP-клиент для обращения к backend
│   ├── styles.py                # QSS-стили
│   ├── build.py                 # Скрипт сборки (PyInstaller)
│   └── requirements.txt         # Зависимости desktop
├── requirements.txt             # Зависимости backend
├── run.py                       # Альтернативный запуск сервера
├── env.example.txt              # Шаблон .env
└── docs.md                      # Документация API
```

## 🔧 API

### `POST /analyze_text`
Анализ текста конкурента.

**Возвращает:**
| Поле | Тип | Описание |
|---|---|---|
| `strengths` | `string[]` | Сильные стороны |
| `weaknesses` | `string[]` | Слабые стороны |
| `unique_offers` | `string[]` | Уникальные предложения |
| `recommendations` | `string[]` | Рекомендации |
| `summary` | `string` | Общее резюме |
| `competitive_threat_score` | `int` 0–10 | Уровень угрозы конкурента |

### `POST /analyze_image`
Пакетный анализ изображений (до 10 файлов: PNG, JPG, GIF, WEBP).

**Возвращает:**
| Поле | Тип | Описание |
|---|---|---|
| `description` | `string` | Описание / сводное сравнение |
| `marketing_insights` | `string[]` | Маркетинговые инсайты |
| `visual_style_score` | `int` 0–10 | Оценка визуального стиля |
| `visual_style_analysis` | `string` | Детальный анализ стиля |
| `animation_potential` | `int` 0–10 | Потенциал для анимации/motion |
| `recommendations` | `string[]` | Рекомендации |

### `POST /parse_demo`
Парсинг сайта через Selenium Chrome: извлекает title, h1, первый абзац, делает скриншот и анализирует его через Vision API.

### `GET /history`
Последние 10 запросов.

### `DELETE /history`
Очистить историю.

### `GET /health`
Проверка работоспособности сервиса.

## 🛠️ Технологии

| Слой | Стек |
|---|---|
| Backend | FastAPI, Python 3.9+, Uvicorn |
| AI | OpenAI GPT-4o-mini (текст + Vision) |
| Парсинг | Selenium, ChromeDriver, webdriver-manager |
| Frontend | Vanilla JS, CSS3 (тёмная тема) |
| Desktop | PyQt6, PyInstaller |
| Валидация | Pydantic v2 |

## ⚠️ Требования

- Python 3.9+
- OpenAI API ключ с доступом к GPT-4o-mini
- Google Chrome (для парсинга сайтов)
- Интернет-соединение

## 📝 Лицензия

MIT License
