# Практическая работа №9. Экспорт таблицы «Книга» в формат XLSX.
# Данные берутся прямо из базы internet_magazin_knig (библиотека psycopg),
# лист Excel формируется библиотекой openpyxl.
import psycopg
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill

FILE = "Книга.xlsx"

conn = psycopg.connect(host="localhost", port=5432, dbname="internet_magazin_knig",
                       user="postgres", password="postgres")
with conn, conn.cursor() as cur:
    cur.execute("SELECT * FROM Книга ORDER BY id_книги;")
    names = [d.name for d in cur.description]
    rows = cur.fetchall()

wb = Workbook()
ws = wb.active
ws.title = "Книга"

thin = Side(style="thin", color="000000")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

# строка заголовка
ws.append(names)
for c in ws[1]:
    c.font = Font(name="Calibri", size=11, bold=True)
    c.fill = PatternFill("solid", fgColor="D9E1F2")
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.border = border

# строки данных
for r in rows:
    ws.append(list(r))
for row in ws.iter_rows(min_row=2):
    for c in row:
        c.border = border
    row[4].number_format = "0.00"          # Цена

# ширина столбцов по самому длинному значению
for col in ws.columns:
    width = max(len(str(c.value)) for c in col) * 1.2 + 3
    ws.column_dimensions[col[0].column_letter].width = width

ws.freeze_panes = "A2"
wb.save(FILE)
print(f"Выгружено строк: {len(rows)} -> {FILE}")
