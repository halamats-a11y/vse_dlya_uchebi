-- Практическая работа №10. Задача 4. Проверка импорта (SELECT)
-- 1) Сколько записей стало: клиентов было 5, авторов 9
SELECT (SELECT COUNT(*) FROM Клиент) AS Клиентов,
       (SELECT COUNT(*) FROM Автор)  AS Авторов;

-- 2) Новые клиенты из CSV (номера 6–15)
SELECT * FROM Клиент WHERE ID_клиента > 5 ORDER BY ID_клиента;

-- 3) Новые авторы из Excel (номера 10–19)
SELECT * FROM Автор WHERE ID_автора > 9 ORDER BY ID_автора;

-- 4) Пустые значения пришли как NULL, а не как пустая строка
SELECT COUNT(*) FILTER (WHERE Отчество IS NULL) AS Отчество_NULL,
       COUNT(*) FILTER (WHERE Отчество = '')     AS Отчество_пусто,
       COUNT(*) FILTER (WHERE Телефон IS NULL)  AS Телефон_NULL
FROM Клиент WHERE ID_клиента > 5;
