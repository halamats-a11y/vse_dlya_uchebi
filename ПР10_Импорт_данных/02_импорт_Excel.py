# Практическая работа №10. Задача 3. Импорт данных из Excel (XLSX)
# PostgreSQL не умеет читать .xlsx напрямую, поэтому файл читает
# библиотека openpyxl, а строки вставляет библиотека psycopg.
import psycopg
from openpyxl import load_workbook

FILE = "Авторы_импорт.xlsx"

wb = load_workbook(FILE, read_only=True)
ws = wb["Авторы"]
rows = list(ws.iter_rows(min_row=2, values_only=True))   # 1-я строка — заголовок

data = []
for фамилия, имя, отчество, страна, дата in rows:
    if not фамилия:                     # пустая строка в конце листа — пропускаем
        continue
    data.append((фамилия, имя, отчество or None, страна, дата))

conn = psycopg.connect(host="localhost", port=5432, dbname="internet_magazin_knig",
                       user="postgres", password="postgres")
with conn, conn.cursor() as cur:        # with conn — одна транзакция: всё или ничего
    cur.executemany(
        "INSERT INTO Автор (Фамилия, Имя, Отчество, Страна, Дата_рождения) "
        "VALUES (%s, %s, %s, %s, %s)",
        data)
    cur.execute("SELECT COUNT(*) FROM Автор")
    всего = cur.fetchone()[0]

print(f"Прочитано строк из {FILE}: {len(rows)}")
print(f"Добавлено в таблицу Автор: {len(data)}")
print(f"Всего авторов в базе: {всего}")
