-- Домашнее задание по SQL

-- =============================================
-- Часть 1: Базовые операции (INSERT, UPDATE, DELETE)
-- =============================================

-- 1.1 Три ручных запроса INSERT для добавления тестовых товаров
INSERT INTO Products (Name, Description, Category, Price, SKU)
VALUES ('Супер-наушники', 'Отличный звук и шумоподавление', 'Электроника', 12500.00, 'TESTSKU001');

INSERT INTO Products (Name, Description, Category, Price, SKU)
VALUES ('Книга "SQL для начинающих"', 'Лучшее пособие по базам данных', 'Книги', 1500.50, 'TESTSKU002');

INSERT INTO Products (Name, Description, Category, Price, SKU)
VALUES ('Умный чайник', 'Включается с телефона', 'Дом', 4200.00, 'TESTSKU003');

-- 1.2 Пример массовой вставки (добавление нескольких строк одним запросом)
INSERT INTO Products (Name, Description, Category, Price, SKU) VALUES
('Спортивный коврик', 'Для йоги и фитнеса', 'Спорт', 999.00, 'MASS001'),
('Футболка "Вайб-кодер"', '100% хлопок', 'Одежда', 1800.00, 'MASS002');


-- 2. Три осмысленных запроса UPDATE с WHERE
-- Скидка 10% на все товары из категории "Электроника"
UPDATE Products
SET Price = Price * 0.9
WHERE Category = 'Электроника';

-- Обновление цены конкретного товара по его артикулу (SKU)
UPDATE Products
SET Price = 1350.00
WHERE SKU = 'TESTSKU002';

-- Переименование категории для всех товаров
UPDATE Products
SET Category = 'Товары для дома'
WHERE Category = 'Дом';


-- 3. Один запрос DELETE с безопасным WHERE
-- Удаляем все тестовые записи, которые мы добавили вручную
DELETE FROM Products
WHERE SKU LIKE 'TESTSKU%';


-- =============================================
-- Часть 2: Чтение и анализ (SELECT, GROUP BY, LIKE, JOIN)
-- =============================================

-- 4. SELECT с WHERE, ORDER BY и LIMIT (топ-5 самых дорогих товаров)
SELECT Name, Price, Category
FROM Products
WHERE Price > 5000
ORDER BY Price DESC
LIMIT 5;


-- 5. Агрегация: группировка по категориям, где товаров больше 5
SELECT
    Category,
    COUNT(*) AS Product_Count,
    AVG(Price) AS Average_Price
FROM Products
GROUP BY Category
HAVING COUNT(*) > 5;


-- 6. Поиск по шаблону LIKE (регистронезависимый)
-- Находим все товары, чей артикул начинается на 'ABC'
SELECT Name, SKU, Price
FROM Products
WHERE UPPER(SKU) LIKE 'ABC%';


-- 7. JOIN: сводная выборка заказов с названием товара и суммой по категориям
-- Сначала добавим несколько заказов для тестовых товаров, чтобы JOIN был нагляднее
INSERT INTO Orders (Product_ID, Quantity, Order_Date) VALUES
(121, 2, date('now')), -- Супер-наушники
(124, 1, date('now')); -- Футболка

-- Сам запрос JOIN
SELECT
    p.Category,
    SUM(o.Quantity) AS Total_Quantity_Ordered
FROM Orders o
JOIN Products p ON o.Product_ID = p.ID
GROUP BY p.Category;


-- =============================================
-- Часть 3: Безопасность (Демонстрация SQL-инъекции)
-- =============================================

-- Этот код не для выполнения, а для демонстрации в отчете.

-- 8.1. НЕБЕЗОПАСНЫЙ пример (Python): конкатенация строк
-- РИСК: Злоумышленник может ввести в 'user_input' вредоносный код,
-- например: "1' OR '1'='1", чтобы обойти проверку. [cite: 311, 314]
-- user_input = "TESTSKU001"
-- query = f"SELECT * FROM Products WHERE SKU = '{user_input}';"
-- print(query)

-- 8.2. БЕЗОПАСНЫЙ пример (Python): параметризованный запрос
-- ПРЕИМУЩЕСТВО: Драйвер базы данных сам безопасно подставляет
-- значение вместо '?', не давая выполнить вредоносный код.
-- user_input = "TESTSKU001"
-- query = "SELECT * FROM Products WHERE SKU = ?;"
-- cursor.execute(query, (user_input,))