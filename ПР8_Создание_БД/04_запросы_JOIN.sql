-- Практическая работа №8. Задача 4. Выборка из нескольких таблиц (JOIN)

-- Запрос 1 (INNER JOIN). Заказы: клиент, город доставки, статус и дата
SELECT z.ID_заказа,
       k.Фамилия || ' ' || k.Имя AS Клиент,
       a.Город,
       s.Название               AS Статус,
       z.Дата_оформления
FROM Заказ z
INNER JOIN Клиент k         ON k.ID_клиента = z.ID_клиента
INNER JOIN Адрес_доставки a ON a.ID_адреса  = z.ID_адреса
INNER JOIN Статус_заказа s  ON s.ID_статуса = z.ID_статуса
ORDER BY z.ID_заказа;

-- Запрос 2 (INNER JOIN). Книги с авторами и издательством
SELECT b.Название                AS Книга,
       av.Фамилия || ' ' || av.Имя AS Автор,
       i.Название                AS Издательство,
       b.Цена
FROM Книга b
INNER JOIN Книга_Автор ka  ON ka.ID_книги = b.ID_книги
INNER JOIN Автор av        ON av.ID_автора = ka.ID_автора
INNER JOIN Издательство i  ON i.ID_издательства = b.ID_издательства
ORDER BY b.Название, Автор;

-- Запрос 3 (LEFT JOIN). Все клиенты, сколько у них заказов и на какую сумму оплачено
-- (клиент без заказов тоже попадает в результат)
SELECT k.Фамилия || ' ' || k.Имя        AS Клиент,
       COUNT(z.ID_заказа)               AS Заказов,
       COALESCE(SUM(o.Сумма), 0)        AS Оплачено
FROM Клиент k
LEFT JOIN Заказ z  ON z.ID_клиента = k.ID_клиента
LEFT JOIN Оплата o ON o.ID_заказа  = z.ID_заказа
GROUP BY k.ID_клиента, k.Фамилия, k.Имя
ORDER BY Заказов DESC, Клиент;

-- Запрос 4 (LEFT JOIN). Заказы, которые ещё не оплачены
SELECT z.ID_заказа,
       k.Фамилия || ' ' || k.Имя AS Клиент,
       s.Название               AS Статус
FROM Заказ z
LEFT JOIN Оплата o         ON o.ID_заказа  = z.ID_заказа
INNER JOIN Клиент k        ON k.ID_клиента = z.ID_клиента
INNER JOIN Статус_заказа s ON s.ID_статуса = z.ID_статуса
WHERE o.ID_оплаты IS NULL
ORDER BY z.ID_заказа;
