-- Практическая работа №8. Задача 2. Создание таблиц
-- Выполнять в базе internet_magazin_knig
-- Схема взята из ПР7 (приведена к 3НФ)

-- 1. Клиент
CREATE TABLE Клиент (
    ID_клиента        SERIAL       PRIMARY KEY,
    Фамилия           VARCHAR(50)  NOT NULL,
    Имя               VARCHAR(50)  NOT NULL,
    Отчество          VARCHAR(50),
    Email             VARCHAR(100) NOT NULL UNIQUE CHECK (Email LIKE '%@%'),
    Телефон           VARCHAR(20),
    Дата_регистрации  DATE         NOT NULL DEFAULT CURRENT_DATE
);

-- 2. Адрес доставки (у одного клиента может быть несколько адресов)
CREATE TABLE Адрес_доставки (
    ID_адреса   SERIAL       PRIMARY KEY,
    ID_клиента  INTEGER      NOT NULL,
    Город       VARCHAR(60)  NOT NULL,
    Улица       VARCHAR(100) NOT NULL,
    Дом         VARCHAR(10)  NOT NULL,
    Квартира    VARCHAR(10),
    FOREIGN KEY (ID_клиента) REFERENCES Клиент (ID_клиента)
        ON DELETE CASCADE ON UPDATE CASCADE
);

-- 3. Издательство
CREATE TABLE Издательство (
    ID_издательства  SERIAL       PRIMARY KEY,
    Название         VARCHAR(100) NOT NULL UNIQUE,
    Город            VARCHAR(60),
    Телефон          VARCHAR(20)
);

-- 4. Книга
CREATE TABLE Книга (
    ID_книги              SERIAL        PRIMARY KEY,
    ISBN                  VARCHAR(17)   NOT NULL UNIQUE,
    Название              VARCHAR(200)  NOT NULL,
    Год_издания           SMALLINT      CHECK (Год_издания BETWEEN 1450 AND 2100),
    Цена                  NUMERIC(10,2) NOT NULL CHECK (Цена >= 0),
    Количество_на_складе  INTEGER       NOT NULL DEFAULT 0 CHECK (Количество_на_складе >= 0),
    ID_издательства       INTEGER       NOT NULL,
    FOREIGN KEY (ID_издательства) REFERENCES Издательство (ID_издательства)
        ON DELETE RESTRICT ON UPDATE CASCADE
);

-- 5. Автор
CREATE TABLE Автор (
    ID_автора      SERIAL      PRIMARY KEY,
    Фамилия        VARCHAR(50) NOT NULL,
    Имя            VARCHAR(50) NOT NULL,
    Отчество       VARCHAR(50),
    Страна         VARCHAR(60),
    Дата_рождения  DATE
);

-- 6. Книга_Автор (связь многие ко многим)
CREATE TABLE Книга_Автор (
    ID_книги   INTEGER NOT NULL,
    ID_автора  INTEGER NOT NULL,
    PRIMARY KEY (ID_книги, ID_автора),
    FOREIGN KEY (ID_книги) REFERENCES Книга (ID_книги)
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (ID_автора) REFERENCES Автор (ID_автора)
        ON DELETE RESTRICT ON UPDATE CASCADE
);

-- 7. Жанр
CREATE TABLE Жанр (
    ID_жанра  SERIAL      PRIMARY KEY,
    Название  VARCHAR(50) NOT NULL UNIQUE
);

-- 8. Книга_Жанр (связь многие ко многим)
CREATE TABLE Книга_Жанр (
    ID_книги  INTEGER NOT NULL,
    ID_жанра  INTEGER NOT NULL,
    PRIMARY KEY (ID_книги, ID_жанра),
    FOREIGN KEY (ID_книги) REFERENCES Книга (ID_книги)
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (ID_жанра) REFERENCES Жанр (ID_жанра)
        ON DELETE RESTRICT ON UPDATE CASCADE
);

-- 9. Статус заказа (справочник)
CREATE TABLE Статус_заказа (
    ID_статуса  SERIAL      PRIMARY KEY,
    Название    VARCHAR(20) NOT NULL UNIQUE
);

-- 10. Заказ
CREATE TABLE Заказ (
    ID_заказа        SERIAL    PRIMARY KEY,
    ID_клиента       INTEGER   NOT NULL,
    ID_адреса        INTEGER   NOT NULL,
    ID_статуса       INTEGER   NOT NULL,
    Дата_оформления  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (ID_клиента) REFERENCES Клиент (ID_клиента)
        ON DELETE RESTRICT ON UPDATE CASCADE,
    FOREIGN KEY (ID_адреса) REFERENCES Адрес_доставки (ID_адреса)
        ON DELETE RESTRICT ON UPDATE CASCADE,
    FOREIGN KEY (ID_статуса) REFERENCES Статус_заказа (ID_статуса)
        ON DELETE RESTRICT ON UPDATE CASCADE
);

-- 11. Позиция заказа (какие книги в заказе)
CREATE TABLE Позиция_заказа (
    ID_заказа              INTEGER       NOT NULL,
    ID_книги               INTEGER       NOT NULL,
    Количество             INTEGER       NOT NULL CHECK (Количество > 0),
    Цена_на_момент_заказа  NUMERIC(10,2) NOT NULL CHECK (Цена_на_момент_заказа >= 0),
    PRIMARY KEY (ID_заказа, ID_книги),
    FOREIGN KEY (ID_заказа) REFERENCES Заказ (ID_заказа)
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (ID_книги) REFERENCES Книга (ID_книги)
        ON DELETE RESTRICT ON UPDATE CASCADE
);

-- 12. Оплата (одна оплата на заказ)
CREATE TABLE Оплата (
    ID_оплаты      SERIAL        PRIMARY KEY,
    ID_заказа      INTEGER       NOT NULL UNIQUE,
    Дата_оплаты    TIMESTAMP     NOT NULL,
    Сумма          NUMERIC(10,2) NOT NULL CHECK (Сумма > 0),
    Способ_оплаты  VARCHAR(20)   NOT NULL CHECK (Способ_оплаты IN ('карта', 'СБП', 'наличные')),
    FOREIGN KEY (ID_заказа) REFERENCES Заказ (ID_заказа)
        ON DELETE RESTRICT ON UPDATE CASCADE
);

-- Индексы по внешним ключам (ускоряют JOIN)
CREATE INDEX ix_адрес_клиент   ON Адрес_доставки (ID_клиента);
CREATE INDEX ix_книга_изд      ON Книга (ID_издательства);
CREATE INDEX ix_заказ_клиент   ON Заказ (ID_клиента);
CREATE INDEX ix_позиция_книга  ON Позиция_заказа (ID_книги);
