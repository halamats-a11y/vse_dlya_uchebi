-- Практическая работа №8. Задача 1. Создание базы данных
-- СУБД: PostgreSQL
-- Выполнять, подключившись к базе postgres

DROP DATABASE IF EXISTS internet_magazin_knig;

CREATE DATABASE internet_magazin_knig
    WITH
    ENCODING = 'UTF8'
    TEMPLATE = template0
    CONNECTION LIMIT = -1;

COMMENT ON DATABASE internet_magazin_knig IS 'База данных интернет-магазина книг';

-- Настройки базы: формат даты день.месяц.год и московское время
ALTER DATABASE internet_magazin_knig SET datestyle TO 'ISO, DMY';
ALTER DATABASE internet_magazin_knig SET timezone TO 'Europe/Moscow';
