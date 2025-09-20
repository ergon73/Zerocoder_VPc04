import sqlite3
import random
from faker import Faker

# Инициализация Faker для генерации случайных данных
fake = Faker('ru_RU')

# --- СПИСКИ СЛОВ ДЛЯ РЕАЛИСТИЧНЫХ НАЗВАНИЙ ---
# Бренды для разных категорий
brands = {
    'Электроника': ['Sony', 'Samsung', 'Apple', 'Xiaomi', 'Huawei', 'JBL', 'Philips', 'Canon'],
    'Книги': ['АСТ', 'Эксмо', 'Питер', 'Манн, Иванов и Фербер', 'Альпина', 'Росмэн'],
    'Товары для дома': ['IKEA', 'Zara Home', 'H&M Home', 'Leroy Merlin', 'OBI', 'Castorama'],
    'Одежда': ['Nike', 'Adidas', 'Zara', 'H&M', 'Uniqlo', 'Gap', 'Levi\'s', 'Puma'],
    'Спорт': ['Nike', 'Adidas', 'Reebok', 'Under Armour', 'Puma', 'Decathlon', 'Wilson']
}

# Детализированные списки товаров с характеристиками
product_details = {
    'Электроника': [
        ('наушники', 'беспроводные', 2000, 15000),
        ('смарт-часы', 'с GPS', 5000, 25000),
        ('весы', 'умные', 1500, 8000),
        ('клавиатура', 'механическая', 3000, 12000),
        ('мышь', 'игровая', 1000, 5000),
        ('монитор', '4K', 15000, 50000),
        ('планшет', '10 дюймов', 8000, 30000),
        ('смартфон', 'с NFC', 10000, 80000),
        ('ноутбук', 'игровой', 50000, 150000),
        ('фотоаппарат', 'зеркальный', 20000, 100000)
    ],
    'Книги': [
        ('роман', 'современный', 300, 800),
        ('детектив', 'классический', 250, 600),
        ('учебник', 'по программированию', 800, 2000),
        ('сборник рассказов', 'фантастических', 400, 900),
        ('энциклопедия', 'детская', 500, 1200),
        ('биография', 'известной личности', 600, 1500),
        ('самоучитель', 'по английскому', 400, 1000),
        ('атлас', 'мира', 700, 1500),
        ('словарь', 'толковый', 300, 800),
        ('художественная литература', 'зарубежная', 350, 900)
    ],
    'Товары для дома': [
        ('светильник', 'LED', 800, 3000),
        ('органайзер', 'для кухни', 500, 2000),
        ('подушка', 'ортопедическая', 600, 2500),
        ('чайник', 'электрический', 1000, 5000),
        ('термос', 'из нержавеющей стали', 800, 3000),
        ('ковер', 'персидский', 2000, 15000),
        ('зеркало', 'в полный рост', 1200, 5000),
        ('ваза', 'керамическая', 400, 2000),
        ('шторы', 'блэкаут', 1000, 4000),
        ('постельное белье', 'сатин', 800, 3000)
    ],
    'Одежда': [
        ('кроссовки', 'беговые', 2000, 8000),
        ('футболка', 'хлопковая', 500, 2000),
        ('куртка', 'демисезонная', 3000, 12000),
        ('свитер', 'шерстяной', 1500, 5000),
        ('джинсы', 'классические', 2000, 6000),
        ('платье', 'вечернее', 2500, 8000),
        ('рубашка', 'деловая', 1000, 4000),
        ('брюки', 'офисные', 1500, 5000),
        ('пальто', 'зимнее', 5000, 20000),
        ('шорты', 'спортивные', 800, 2500)
    ],
    'Спорт': [
        ('гантели', 'разборные', 1000, 5000),
        ('коврик для йоги', 'антискользящий', 500, 2000),
        ('бутылка для воды', 'спортивная', 300, 1000),
        ('эспандер', 'резиновый', 200, 800),
        ('скакалка', 'скоростная', 300, 1000),
        ('мяч', 'футбольный', 800, 3000),
        ('ракетка', 'теннисная', 2000, 8000),
        ('велосипед', 'горный', 15000, 50000),
        ('лыжи', 'горные', 8000, 25000),
        ('коньки', 'фигурные', 2000, 8000)
    ]
}

# --- ПОДГОТОВКА БАЗЫ ДАННЫХ ---
def setup_database():
    """Создает базу данных и таблицы products и orders."""
    conn = sqlite3.connect('shop.db')
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS orders")
    cursor.execute("DROP TABLE IF EXISTS products")
    cursor.execute("""
    CREATE TABLE Products (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Name TEXT NOT NULL,
        Description TEXT,
        Category TEXT,
        Price REAL,
        SKU TEXT UNIQUE
    );
    """)
    cursor.execute("""
    CREATE TABLE Orders (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Product_ID INTEGER,
        Quantity INTEGER,
        Order_Date DATE,
        FOREIGN KEY (Product_ID) REFERENCES Products(ID)
    );
    """)
    print("База данных и таблицы успешно созданы.")
    conn.commit()
    conn.close()

# --- УЛУЧШЕННАЯ ГЕНЕРАЦИЯ ДАННЫХ ---
def seed_data():
    """Заполняет таблицы более реалистичными случайными данными."""
    conn = sqlite3.connect('shop.db')
    cursor = conn.cursor()

    categories = list(product_details.keys())
    products = []
    
    for _ in range(120):
        category = random.choice(categories)
        # Выбираем случайный товар из категории
        product_name, characteristic, min_price, max_price = random.choice(product_details[category])
        brand = random.choice(brands[category])
        
        # Создаем осмысленное название
        name = f"{brand} {product_name} {characteristic}"
        
        # Генерируем реалистичное описание
        descriptions = {
            'Электроника': [
                f"Современные {product_name} {characteristic} от бренда {brand}. Отличное качество и надежность.",
                f"Высокотехнологичные {product_name} с {characteristic}. Идеально подходит для ежедневного использования.",
                f"Инновационные {product_name} {characteristic} для комфортного использования. Гарантия качества и долговечности."
            ],
            'Книги': [
                f"{product_name.title()} {characteristic} от издательства {brand}. Интересное содержание и качественное оформление.",
                f"Качественная {product_name} {characteristic} для широкого круга читателей. Рекомендуется к прочтению.",
                f"Популярная {product_name} {characteristic} от {brand}. Отличный выбор для досуга и обучения."
            ],
            'Товары для дома': [
                f"Стильные {product_name} {characteristic} от {brand}. Создаст уют в вашем доме.",
                f"Практичные {product_name} {characteristic} для вашего дома. Сочетание функциональности и дизайна.",
                f"Качественные {product_name} {characteristic} от бренда {brand}. Долговечность и надежность."
            ],
            'Одежда': [
                f"Модные {product_name} {characteristic} от {brand}. Стильный дизайн и комфорт.",
                f"Стильные {product_name} {characteristic} для повседневной носки. Качественные материалы и пошив.",
                f"Качественные {product_name} {characteristic} от бренда {brand}. Идеально подходит для любого случая."
            ],
            'Спорт': [
                f"Профессиональные {product_name} {characteristic} от {brand}. Для серьезных тренировок.",
                f"Надежные {product_name} {characteristic} для активного образа жизни. Прочность и функциональность.",
                f"Качественные {product_name} {characteristic} от бренда {brand}. Поможет достичь ваших целей."
            ]
        }
        
        description = random.choice(descriptions[category])
        
        # Генерируем цену в реалистичном диапазоне для товара
        price = round(random.uniform(min_price, max_price), 2)
        
        # Создаем реалистичный SKU
        sku_prefix = {
            'Электроника': 'ELC',
            'Книги': 'BOK', 
            'Товары для дома': 'HOM',
            'Одежда': 'CLT',
            'Спорт': 'SPT'
        }
        sku = f"{sku_prefix[category]}{fake.unique.random_number(digits=6)}"
        
        products.append((name, description, category, price, sku))

    cursor.executemany("""
    INSERT INTO Products (Name, Description, Category, Price, SKU)
    VALUES (?, ?, ?, ?, ?);
    """, products)
    print(f"{len(products)} товаров добавлено в таблицу Products.")

    # Генерируем более реалистичные заказы
    orders = []
    for _ in range(50):  # Увеличиваем количество заказов
        product_id = random.randint(1, 120)
        # Количество зависит от типа товара (книги покупают больше, дорогие товары - меньше)
        if random.random() < 0.3:  # 30% заказов - оптовые
            quantity = random.randint(5, 20)
        else:  # 70% заказов - розничные
            quantity = random.randint(1, 4)
        
        # Более реалистичные даты заказов (больше заказов в последние месяцы)
        if random.random() < 0.6:
            order_date = fake.date_between(start_date='-3m', end_date='today')
        else:
            order_date = fake.date_between(start_date='-1y', end_date='-3m')
        
        orders.append((product_id, quantity, order_date))

    cursor.executemany("""
    INSERT INTO Orders (Product_ID, Quantity, Order_Date)
    VALUES (?, ?, ?);
    """, orders)
    print(f"{len(orders)} заказов добавлено в таблицу Orders.")

    conn.commit()
    conn.close()


if __name__ == "__main__":
    setup_database()
    seed_data()
    print("Генерация данных завершена. Файл shop.db готов к работе.")