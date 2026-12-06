-- Практическая работа №9. Задача 4. Экспорт в JSON
-- row_to_json превращает строку таблицы в JSON-объект (поля в том же порядке, что в таблице).
-- Файл собирается построчно: «[», потом по одной книге на строку через запятую, потом «]».
-- Каждая строка результата запроса — одна строка файла.

COPY (
    SELECT стр FROM (
        SELECT 0 AS n, '[' AS стр
        UNION ALL
        SELECT k.ID_книги,
               '  ' || row_to_json(k)::text ||
               CASE WHEN lead(k.ID_книги) OVER (ORDER BY k.ID_книги) IS NULL
                    THEN '' ELSE ',' END        -- после последней книги запятой нет
        FROM Книга k
        UNION ALL
        SELECT 1000000, ']'
    ) t
    ORDER BY n
) TO '/srv/pr9/Книга.json' WITH (ENCODING 'UTF8');
