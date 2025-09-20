# 🚀 Руководство по установке и настройке

Этот документ поможет вам быстро настроить и запустить проект локально.

## 📋 Требования

### Системные требования
- **Python 3.7+** (рекомендуется Python 3.9+)
- **Git** для клонирования репозитория
- **SQLite** (входит в состав Python)

### Опционально
- **SQLite Browser** для визуального просмотра базы данных
- **IDE** (VS Code, PyCharm, или любой другой)

## 🛠️ Установка

### 1. Клонирование репозитория
```bash
git clone https://github.com/ваш-username/VPc04.git
cd VPc04
```

### 2. Создание виртуального окружения (рекомендуется)
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 4. Генерация тестовых данных
```bash
python seed.py
```

## ✅ Проверка установки

### Проверка генерации данных
```bash
python seed.py
```
Ожидаемый вывод:
```
База данных и таблицы успешно созданы.
120 товаров добавлено в таблицу Products.
50 заказов добавлено в таблицу Orders.
Генерация данных завершена. Файл shop.db готов к работе.
```

### Проверка базы данных
```bash
# Проверка количества товаров
sqlite3 shop.db "SELECT COUNT(*) FROM Products;"

# Проверка количества заказов
sqlite3 shop.db "SELECT COUNT(*) FROM Orders;"

# Просмотр первых 5 товаров
sqlite3 shop.db "SELECT Name, Price FROM Products LIMIT 5;"
```

## 🎯 Быстрый старт

### 1. Запуск SQL-запросов
```bash
# Выполнение всех запросов из файла
sqlite3 shop.db < queries.sql

# Или интерактивный режим
sqlite3 shop.db
```

### 2. Просмотр данных
```bash
# Просмотр всех товаров
sqlite3 shop.db "SELECT * FROM Products;"

# Просмотр всех заказов
sqlite3 shop.db "SELECT * FROM Orders;"
```

## 🔧 Настройка IDE

### VS Code
1. Установите расширение "Python"
2. Установите расширение "SQLite Viewer"
3. Откройте папку проекта в VS Code

### PyCharm
1. Откройте проект в PyCharm
2. Настройте интерпретатор Python
3. Установите плагин для работы с SQLite

## 🗄️ Работа с базой данных

### SQLite Browser (GUI)
1. Скачайте и установите [SQLite Browser](https://sqlitebrowser.org/)
2. Откройте файл `shop.db`
3. Просматривайте и редактируйте данные

### Командная строка
```bash
# Подключение к базе
sqlite3 shop.db

# Просмотр схемы таблиц
.schema

# Выход
.quit
```

## 🐛 Решение проблем

### Проблема: "python не является внутренней или внешней командой"
**Решение:** Убедитесь, что Python установлен и добавлен в PATH

### Проблема: "ModuleNotFoundError: No module named 'faker'"
**Решение:** Установите зависимости:
```bash
pip install -r requirements.txt
```

### Проблема: "sqlite3: command not found"
**Решение:** SQLite должен быть встроен в Python. Если проблема остается, установите SQLite отдельно.

### Проблема: База данных не создается
**Решение:** Проверьте права доступа к папке и убедитесь, что Python может создавать файлы.

## 📁 Структура после установки

```
VPc04/
├── .venv/                 # Виртуальное окружение (если создано)
├── .gitignore            # Исключения для Git
├── CHANGELOG.md          # История изменений
├── CONTRIBUTING.md       # Руководство по участию
├── LICENSE               # Лицензия MIT
├── README.md             # Основная документация
├── requirements.txt      # Зависимости Python
├── SETUP.md              # Этот файл
├── seed.py               # Генератор данных
├── queries.sql           # SQL-запросы
├── shop.db               # База данных (создается после запуска seed.py)
└── screenshots/          # Скриншоты
    ├── products.jpg
    ├── orders.jpg
    ├── select-1.jpg
    ├── select-2.jpg
    ├── insert-1.jpg
    ├── insert-2.jpg
    ├── update.jpg
    ├── delete-1.jpg
    ├── delete-2.jpg
    ├── join.jpg
    └── диаграмма.jpg
```

## 🎓 Следующие шаги

1. **Изучите код:** Просмотрите `seed.py` для понимания генерации данных
2. **Выполните запросы:** Изучите `queries.sql` и выполните их
3. **Экспериментируйте:** Создайте свои SQL-запросы
4. **Изучите скриншоты:** Просмотрите папку `screenshots/` для понимания результатов

## 💡 Полезные команды

```bash
# Перегенерация данных
python seed.py

# Очистка и пересоздание базы
rm shop.db && python seed.py

# Просмотр структуры таблиц
sqlite3 shop.db ".schema"

# Экспорт данных в CSV
sqlite3 shop.db -header -csv "SELECT * FROM Products;" > products.csv

# Создание резервной копии
cp shop.db shop_backup.db
```

---

**Готово!** Теперь вы можете работать с проектом. Если у вас возникли вопросы, создайте Issue в репозитории.
