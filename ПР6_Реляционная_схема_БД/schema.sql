-- Практическая работа №6. База данных «Интернет-магазин книг» (3НФ)
-- СУБД: PostgreSQL 13+

CREATE TABLE Клиент (
    ID_клиента        SERIAL       PRIMARY KEY,
    Фамилия           VARCHAR(50)  NOT NULL,
    Имя               VARCHAR(50)  NOT NULL,
    Отчество          VARCHAR(50),
    Email             VARCHAR(100) NOT NULL UNIQUE,
    Телефон           VARCHAR(20),
    Дата_регистрации  DATE         NOT NULL DEFAULT CURRENT_DATE
);

CREATE TABLE Адрес_доставки (
    ID_адреса   SERIAL       PRIMARY KEY,
    ID_клиента  INTEGER      NOT NULL REFERENCES Клиент (ID_клиента) ON DELETE CASCADE,
    Город       VARCHAR(60)  NOT NULL,
    Улица       VARCHAR(100) NOT NULL,
    Дом         VARCHAR(10)  NOT NULL,
    Квартира    VARCHAR(10)
);

CREATE TABLE Издательство (
    ID_издательства  SERIAL       PRIMARY KEY,
    Название         VARCHAR(100) NOT NULL UNIQUE,
    Город            VARCHAR(60),
    Телефон          VARCHAR(20)
);

CREATE TABLE Книга (
    ID_книги              SERIAL        PRIMARY KEY,
    ISBN                  VARCHAR(17)   NOT NULL UNIQUE,
    Название              VARCHAR(200)  NOT NULL,
    Год_издания           SMALLINT      CHECK (Год_издания > 0),
    Цена                  NUMERIC(10,2) NOT NULL CHECK (Цена >= 0),
    Количество_на_складе  INTEGER       NOT NULL DEFAULT 0 CHECK (Количество_на_складе >= 0),
    ID_издательства       INTEGER       NOT NULL REFERENCES Издательство (ID_издательства)
);

CREATE TABLE Автор (
    ID_автора      SERIAL      PRIMARY KEY,
    Фамилия        VARCHAR(50) NOT NULL,
    Имя            VARCHAR(50) NOT NULL,
    Отчество       VARCHAR(50),
    Страна         VARCHAR(60),
    Дата_рождения  DATE
);

CREATE TABLE Книга_Автор (
    ID_книги   INTEGER NOT NULL REFERENCES Книга (ID_книги) ON DELETE CASCADE,
    ID_автора  INTEGER NOT NULL REFERENCES Автор (ID_автора) ON DELETE RESTRICT,
    PRIMARY KEY (ID_книги, ID_автора)
);

CREATE TABLE Жанр (
    ID_жанра  SERIAL      PRIMARY KEY,
    Название  VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE Книга_Жанр (
    ID_книги  INTEGER NOT NULL REFERENCES Книга (ID_книги) ON DELETE CASCADE,
    ID_жанра  INTEGER NOT NULL REFERENCES Жанр (ID_жанра) ON DELETE RESTRICT,
    PRIMARY KEY (ID_книги, ID_жанра)
);

CREATE TABLE Статус_заказа (
    ID_статуса  SERIAL      PRIMARY KEY,
    Название    VARCHAR(20) NOT NULL UNIQUE
);

CREATE TABLE Заказ (
    ID_заказа        SERIAL    PRIMARY KEY,
    ID_клиента       INTEGER   NOT NULL REFERENCES Клиент (ID_клиента) ON DELETE RESTRICT,
    ID_адреса        INTEGER   NOT NULL REFERENCES Адрес_доставки (ID_адреса),
    ID_статуса       INTEGER   NOT NULL REFERENCES Статус_заказа (ID_статуса),
    Дата_оформления  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Позиция_заказа (
    ID_заказа              INTEGER       NOT NULL REFERENCES Заказ (ID_заказа) ON DELETE CASCADE,
    ID_книги               INTEGER       NOT NULL REFERENCES Книга (ID_книги) ON DELETE RESTRICT,
    Количество             INTEGER       NOT NULL CHECK (Количество > 0),
    Цена_на_момент_заказа  NUMERIC(10,2) NOT NULL CHECK (Цена_на_момент_заказа >= 0),
    PRIMARY KEY (ID_заказа, ID_книги)
);

CREATE TABLE Оплата (
    ID_оплаты      SERIAL        PRIMARY KEY,
    ID_заказа      INTEGER       NOT NULL UNIQUE REFERENCES Заказ (ID_заказа),
    Дата_оплаты    TIMESTAMP     NOT NULL,
    Сумма          NUMERIC(10,2) NOT NULL CHECK (Сумма > 0),
    Способ_оплаты  VARCHAR(20)   NOT NULL CHECK (Способ_оплаты IN ('карта', 'СБП', 'наличные'))
);

-- Индексы по внешним ключам (ускоряют соединения и поиск)
CREATE INDEX ix_адрес_клиент   ON Адрес_доставки (ID_клиента);
CREATE INDEX ix_книга_изд      ON Книга (ID_издательства);
CREATE INDEX ix_заказ_клиент   ON Заказ (ID_клиента);
CREATE INDEX ix_позиция_книга  ON Позиция_заказа (ID_книги);

-- Справочник статусов (допустимые значения из бизнес-правил ПР5)
INSERT INTO Статус_заказа (Название) VALUES
    ('новый'), ('оплачен'), ('собран'), ('отправлен'), ('доставлен'), ('отменён');

-- Сумма заказа не хранится (производный атрибут), а вычисляется представлением
CREATE VIEW Сумма_заказа AS
SELECT z.ID_заказа,
       COALESCE(SUM(p.Количество * p.Цена_на_момент_заказа), 0) AS Сумма
FROM Заказ z
LEFT JOIN Позиция_заказа p ON p.ID_заказа = z.ID_заказа
GROUP BY z.ID_заказа;
