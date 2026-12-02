-- Практическая работа №10. Задача 5. Ошибки при импорте и их устранение
-- Файл Клиенты_с_ошибками.csv специально содержит ошибки:
--   строка 2 — несуществующая дата 31.02.2026 (несоответствие типов)
--   строка 3 — email ivanov@mail.ru уже есть в базе (дублирование ключа)
--   строка 4 — не заполнено имя (пропуск данных, NOT NULL)
--   строка 5 — email без «@» (нарушение CHECK)
--   строка 7 — полный повтор строки 6 (дубль внутри файла)

-- 5.1. Прямой импорт: COPY останавливается на первой же ошибке,
--      и не загружается НИ ОДНОЙ строки (вся команда отменяется)
COPY Клиент (Фамилия, Имя, Отчество, Email, Телефон, Дата_регистрации)
    FROM '/srv/pr10/Клиенты_с_ошибками.csv'
    WITH (FORMAT csv, HEADER true, DELIMITER ';', ENCODING 'UTF8', NULL '');

-- 5.2. PostgreSQL 17: ON_ERROR ignore пропускает строки с ошибкой ТИПА,
--      но от дублей и пустых обязательных полей не спасает
COPY Клиент (Фамилия, Имя, Отчество, Email, Телефон, Дата_регистрации)
    FROM '/srv/pr10/Клиенты_с_ошибками.csv'
    WITH (FORMAT csv, HEADER true, DELIMITER ';', ENCODING 'UTF8', NULL '',
          ON_ERROR ignore, LOG_VERBOSITY verbose);

-- 5.3. Надёжный способ — промежуточная таблица.
--      Все столбцы TEXT, без ограничений: файл загрузится целиком
DROP TABLE IF EXISTS Клиент_загрузка;
CREATE TABLE Клиент_загрузка (
    Номер_строки      SERIAL,
    Фамилия           TEXT,
    Имя               TEXT,
    Отчество          TEXT,
    Email             TEXT,
    Телефон           TEXT,
    Дата_регистрации  TEXT
);

COPY Клиент_загрузка (Фамилия, Имя, Отчество, Email, Телефон, Дата_регистрации)
    FROM '/srv/pr10/Клиенты_с_ошибками.csv'
    WITH (FORMAT csv, HEADER true, DELIMITER ';', ENCODING 'UTF8', NULL '');

-- 5.4. Проверка каждой строки: что с ней не так
SELECT Номер_строки, Фамилия, Имя, Email, Дата_регистрации,
       CASE
           WHEN Фамилия IS NULL OR Имя IS NULL
               THEN 'Пропуск: не заполнено имя/фамилия'
           WHEN NOT pg_input_is_valid(Дата_регистрации, 'date')
               THEN 'Тип: неверная дата'
           WHEN Email NOT LIKE '%@%'
               THEN 'CHECK: email без @'
           WHEN EXISTS (SELECT 1 FROM Клиент к WHERE к.Email = з.Email)
               THEN 'Дубль: email уже есть в базе'
           WHEN Номер_строки > (SELECT MIN(д.Номер_строки) FROM Клиент_загрузка д
                                WHERE д.Email = з.Email)
               THEN 'Дубль: повтор строки в файле'
           ELSE 'OK'
       END AS Результат_проверки
FROM Клиент_загрузка з
ORDER BY Номер_строки;

-- 5.5. Переносим в Клиент только правильные строки
--      DISTINCT ON (Email) — убирает повтор внутри файла
--      ON CONFLICT (Email) DO NOTHING — пропускает тех, кто уже есть в базе
INSERT INTO Клиент (Фамилия, Имя, Отчество, Email, Телефон, Дата_регистрации)
SELECT DISTINCT ON (Email)
       Фамилия, Имя, Отчество, Email, Телефон, Дата_регистрации::date
FROM Клиент_загрузка
WHERE Фамилия IS NOT NULL AND Имя IS NOT NULL
  AND pg_input_is_valid(Дата_регистрации, 'date')
  AND Email LIKE '%@%'
ORDER BY Email, Номер_строки
ON CONFLICT (Email) DO NOTHING;

-- 5.6. Исправляем ошибки, которые можно исправить (уточнили у клиентов),
--      и загружаем эти строки повторно. Комаров без имени остаётся
--      на доработку — имя придумать нельзя
UPDATE Клиент_загрузка SET Дата_регистрации = '28.02.2026' WHERE Email = 'zaytseva@yandex.ru';
UPDATE Клиент_загрузка SET Email = 'titova@mail.ru'        WHERE Email = 'titova.mail.ru';

INSERT INTO Клиент (Фамилия, Имя, Отчество, Email, Телефон, Дата_регистрации)
SELECT DISTINCT ON (Email)
       Фамилия, Имя, Отчество, Email, Телефон, Дата_регистрации::date
FROM Клиент_загрузка
WHERE Фамилия IS NOT NULL AND Имя IS NOT NULL
  AND pg_input_is_valid(Дата_регистрации, 'date')
  AND Email LIKE '%@%'
ORDER BY Email, Номер_строки
ON CONFLICT (Email) DO NOTHING;

-- 5.7. Итог: кто из файла попал в базу
SELECT ID_клиента, Фамилия, Имя, Email, Дата_регистрации
FROM Клиент
WHERE Email IN (SELECT Email FROM Клиент_загрузка)
ORDER BY ID_клиента;

-- Промежуточная таблица больше не нужна
DROP TABLE Клиент_загрузка;
