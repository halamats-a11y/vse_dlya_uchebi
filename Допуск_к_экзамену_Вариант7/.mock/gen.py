# Генератор макетов окон Access (HTML -> PNG через Playwright)
import os, html
OUT = os.path.dirname(os.path.abspath(__file__))
RED = '#a4373a'
CSS = """
*{box-sizing:border-box}
body{margin:0;padding:18px;background:#fff;font-family:'Segoe UI','Liberation Sans','DejaVu Sans',Arial,sans-serif;font-size:13px;color:#222}
#shot{display:inline-block;position:relative}
.win{border:1px solid #8a8a8a;background:#fff;position:relative;box-shadow:0 2px 8px rgba(0,0,0,.25)}
.title{background:%(R)s;color:#fff;height:30px;display:flex;align-items:center;justify-content:center;font-size:13px;position:relative}
.title .ctl{position:absolute;right:8px;top:6px;letter-spacing:14px;font-size:13px}
.title .ctx{position:absolute;left:0;top:0;height:30px;background:#7d2a2c;padding:7px 12px;font-size:12px}
.tabs{background:%(R)s;color:#fff;display:flex;gap:2px;padding:0 6px;height:28px;align-items:flex-end}
.tab{padding:5px 12px 6px;font-size:13px;position:relative}
.tab.on{background:#f3f3f3;color:%(R)s}
.tab.file{background:#8a2c2f}
.ribbon{background:#f3f3f3;height:100px;display:flex;border-bottom:1px solid #cfcfcf;padding:4px 2px 0}
.grp{display:flex;flex-direction:column;border-right:1px solid #d6d6d6;padding:0 5px}
.grp .btns{display:flex;gap:3px;flex:1;align-items:flex-start}
.grp .gname{text-align:center;color:#666;font-size:11px;padding:2px 0 3px}
.bb{width:66px;text-align:center;font-size:11.5px;line-height:1.15;padding:2px;position:relative;border-radius:2px}
.bb .ic{width:34px;height:34px;margin:2px auto 3px;border-radius:3px;display:flex;align-items:center;justify-content:center;font-weight:bold;font-size:18px;color:#fff}
.sm{display:flex;flex-direction:column;gap:3px;font-size:11.5px;padding-top:2px}
.sm div{position:relative;padding:1px 4px;white-space:nowrap}
.sm i{display:inline-block;width:14px;height:14px;vertical-align:-3px;margin-right:4px;border-radius:2px;background:#9db7d5}
.hl{outline:3px solid #e8000b;outline-offset:1px;z-index:5}
.b{position:absolute;top:calc(50%% - 13px);left:-31px;width:26px;height:26px;border-radius:50%%;background:#e8000b;color:#fff;font-weight:bold;font-size:15px;display:flex;align-items:center;justify-content:center;z-index:20;box-shadow:0 1px 3px rgba(0,0,0,.4);font-family:'DejaVu Sans',Arial}
.body{display:flex;min-height:200px}
.nav{width:200px;border-right:1px solid #cfcfcf;background:#fff;font-size:12.5px}
.nav .hd{background:#e9e9e9;padding:5px 8px;border-bottom:1px solid #d0d0d0;font-weight:600}
.nav .gr{padding:5px 8px;color:%(R)s;font-weight:600;border-bottom:1px solid #eee}
.nav .it{padding:3px 8px 3px 24px;position:relative}
.nav .it i{display:inline-block;width:14px;height:12px;margin-right:5px;vertical-align:-1px;border:1px solid #7a9cc6;background:repeating-linear-gradient(#fff 0 3px,#7a9cc6 3px 4px)}
.work{flex:1;background:#fff;position:relative}
.doctabs{display:flex;background:#f0f0f0;border-bottom:1px solid #ccc}
.doctab{padding:4px 12px;background:#fff;border:1px solid #ccc;border-bottom:none;margin:3px 0 0 4px;font-size:12.5px}
table.g{border-collapse:collapse;font-size:12.5px}
table.g td,table.g th{border:1px solid #c8c8c8;padding:3px 7px;height:24px;text-align:left;white-space:nowrap;position:relative}
table.g th{background:#f2f2f2;font-weight:normal}
.sel{background:#dce6f4}
.rs{width:22px;background:#f2f2f2;text-align:center;padding:0!important;color:#555}
.dd{position:absolute;right:0;top:0;bottom:0;width:18px;background:#e6e6e6;border-left:1px solid #bbb;display:flex;align-items:center;justify-content:center;font-size:9px}
.list{position:absolute;background:#fff;border:1px solid #888;box-shadow:2px 2px 6px rgba(0,0,0,.25);z-index:10;font-size:12.5px}
.list div{padding:2px 10px;white-space:nowrap}
.list .on{background:#cde3f7}
.dlg{position:absolute;background:#f0f0f0;border:1px solid #707070;box-shadow:3px 3px 12px rgba(0,0,0,.35);z-index:15;font-size:12.5px}
.dlg .dt{background:#fff;padding:6px 10px;border-bottom:1px solid #ddd;display:flex;justify-content:space-between}
.dlg .dc{padding:12px 14px 12px 40px}
.b.c{top:-13px;left:-13px}
.b.r{left:auto;right:-31px}
.btn{display:inline-block;border:1px solid #adadad;background:#e1e1e1;padding:3px 16px;min-width:76px;text-align:center;position:relative;margin-left:6px}
.btn.def{border:2px solid #0078d7}
.inp{border:1px solid #7a7a7a;background:#fff;padding:3px 6px;position:relative;display:inline-block}
.lb{border:1px solid #7a7a7a;background:#fff;padding:2px 0;overflow:hidden}
.lb div{padding:1px 6px;white-space:nowrap}
.cb{display:inline-block;width:13px;height:13px;border:1px solid #333;background:#fff;vertical-align:-2px;margin-right:6px;text-align:center;font-size:11px;line-height:11px}
.rb{display:inline-block;width:13px;height:13px;border:1px solid #333;border-radius:50%%;background:#fff;vertical-align:-2px;margin-right:6px;position:relative}
.rb.on:after{content:'';position:absolute;left:3px;top:3px;width:5px;height:5px;border-radius:50%%;background:#222}
.tb{position:absolute;background:#fff;border:1px solid #7a9cc6;box-shadow:1px 1px 3px rgba(0,0,0,.2);font-size:12px;z-index:3}
.tb .th{background:#dfe8f3;padding:3px 8px;font-weight:600;border-bottom:1px solid #7a9cc6}
.tb div{padding:1px 8px;white-space:nowrap;position:relative}
.note{position:absolute;background:#fff7c2;border:1px solid #e0c200;padding:4px 8px;font-size:12.5px;z-index:25;font-weight:600;color:#7a5a00}
""" % {'R': RED}

def badge(n, side='l'): return f'<span class="b {"" if side=="l" else side}">{n}</span>' if n else ''
def H(n): return ' hl' if n else ''
def icon(color, sym=''): return f'<div class="ic" style="background:{color}">{sym}</div>'
def bb(label, color, sym='', n=None):
    return f'<div class="bb{H(n)}">{badge(n,"c")}{icon(color,sym)}{label}</div>'
def grp(name, inner): return f'<div class="grp"><div class="btns">{inner}</div><div class="gname">{name}</div></div>'
def sm(items):  # [(label, n)]
    return '<div class="sm">' + ''.join(f'<div class="{H(n).strip()}">{badge(n,"c")}<i></i>{l}</div>' for l, n in items) + '</div>'

TABS_MAIN = ['Файл', 'Главная', 'Создание', 'Внешние данные', 'Работа с базами данных', 'Справка']
def tabs(names, on, n_on=None):
    s = ''
    for t in names:
        cls = 'tab' + (' on' if t == on else '') + (' file' if t == 'Файл' else '')
        hl = H(n_on) if t == on else ''
        s += f'<div class="{cls}{hl}">{badge(n_on) if t == on else ""}{t}</div>'
    return f'<div class="tabs">{s}</div>'

def nav(items=None, hl=None):
    s = '<div class="nav"><div class="hd">Все объекты Access ‹‹</div>'
    for gname, its in (items or []):
        s += f'<div class="gr">{gname} ˄</div>'
        for it in its:
            n = (hl or {}).get(it)
            s += f'<div class="it{H(n)}">{badge(n)}<i></i>{it}</div>'
    return s + '</div>'

def window(title, tabsbar, ribbon, body, width=1180, ctx=None):
    c = f'<div class="ctx">{ctx}</div>' if ctx else ''
    return (f'<div class="win" style="width:{width}px"><div class="title">{c}{title}<span class="ctl">–▫✕</span></div>'
            f'{tabsbar}<div class="ribbon">{ribbon}</div><div class="body">{body}</div></div>')

def page(name, inner, extra_css=''):
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8') as f:
        f.write(f'<!doctype html><meta charset="utf-8"><style>{CSS}{extra_css}</style><div id="shot">{inner}</div>')

# ------------------------------------------------------------------ 01 стартовый экран
def s01():
    tiles = ''
    for i, (t, c) in enumerate([('Пустая база данных', '#fff'), ('Учёт активов', '#f2e3e3'), ('Контакты', '#f2e3e3'), ('Задачи', '#f2e3e3')]):
        n = 1 if i == 0 else None
        inner = ('<div style="height:110px;border:1px solid #bbb;background:#fff;display:flex;align-items:center;justify-content:center">'
                 '<div style="width:60px;height:70px;border:2px solid #a4373a;border-radius:3px;background:repeating-linear-gradient(#fff 0 10px,#e8c9ca 10px 12px)"></div></div>'
                 if i == 0 else '<div style="height:110px;background:#e8d6d6;border:1px solid #ccc"></div>')
        tiles += f'<div class="{H(n).strip()}" style="width:150px;position:relative">{badge(n,"c")}{inner}<div style="padding:5px 0;font-size:12.5px">{t}</div></div>'
    left = ('<div style="width:170px;background:#a4373a;color:#fff;padding:14px 0;font-size:14px;min-height:430px">'
            '<div style="padding:8px 18px;font-size:22px">Access</div>'
            '<div style="padding:8px 18px;background:#8a2c2f">Главная</div><div style="padding:8px 18px">Создать</div>'
            '<div style="padding:8px 18px">Открыть</div><div style="padding:120px 18px 8px">Учётная запись</div><div style="padding:8px 18px">Параметры</div></div>')
    right = (f'<div style="flex:1;padding:20px 26px;position:relative"><div style="font-size:22px;margin-bottom:14px">Добрый день</div>'
             f'<div style="display:flex;gap:16px">{tiles}</div>'
             '<div style="margin-top:30px;color:#666">Последние файлы: пока ничего нет</div>'
             '<div class="dlg" style="left:250px;top:120px;width:520px;background:#fff">'
             '<div class="dc" style="display:flex;gap:18px;padding:18px">'
             '<div style="width:110px;height:120px;border:1px solid #bbb;display:flex;align-items:center;justify-content:center"><div style="width:60px;height:70px;border:2px solid #a4373a;background:repeating-linear-gradient(#fff 0 10px,#e8c9ca 10px 12px)"></div></div>'
             '<div style="flex:1"><div style="font-size:18px;margin-bottom:12px">Пустая база данных</div>'
             '<div style="color:#555;margin-bottom:4px">Имя файла</div>'
             '<div style="display:flex;align-items:center;gap:8px"><div class="inp hl" style="width:260px">' + badge(2) + 'Компьютерный_магазин.accdb</div>'
             '<div class="hl" style="position:relative;width:28px;height:24px;background:#f5c542;border:1px solid #b8901e;border-radius:2px">' + badge(3,'r') + '</div></div>'
             '<div style="color:#666;font-size:11.5px;margin:6px 0 16px">C:\\Users\\Student\\Documents\\</div>'
             '<div class="hl" style="position:relative;width:96px;height:80px;border:1px solid #bbb;display:flex;flex-direction:column;align-items:center;justify-content:center">' + badge(4) +
             '<div style="width:34px;height:40px;border:2px solid #a4373a;background:#fff"></div><div style="margin-top:4px">Создать</div></div></div></div></div></div>')
    page('01_start', f'<div class="win" style="width:1100px"><div class="title">Access<span class="ctl">–▫✕</span></div><div style="display:flex">{left}{right}</div></div>')

# ------------------------------------------------------------------ 02 лента «Создание»
def s02(name, hl):
    g = lambda k: hl.get(k)
    rib = (grp('Шаблоны', bb('Части приложения', '#7f9db9', '▦')) +
           grp('Таблицы', bb('Таблица', '#5b84b1', '▦') + bb('Конструктор таблиц', '#5b84b1', '✎', g('kt')) + bb('Списки SharePoint', '#5b84b1', '≡')) +
           grp('Запросы', bb('Мастер запросов', '#6d8f3c', '?') + bb('Конструктор запросов', '#6d8f3c', '✎', g('kz'))) +
           grp('Формы', bb('Форма', '#b9772e', '▭') + bb('Конструктор форм', '#b9772e', '✎') + bb('Пустая форма', '#b9772e', '□') +
               sm([('Мастер форм', g('mf')), ('Навигация', None), ('Другие формы', None)])) +
           grp('Отчеты', bb('Отчет', '#7a5ba8', '▤', g('ot')) + bb('Конструктор отчетов', '#7a5ba8', '✎') + bb('Пустой отчет', '#7a5ba8', '□') +
               sm([('Мастер отчетов', g('mo')), ('Наклейки', None)])) +
           grp('Макросы и код', bb('Макрос', '#888', '▶')))
    items = hl.get('_nav', [('Таблицы', [])])
    body = nav(items, hl.get('_navhl')) + '<div class="work" style="height:180px;background:#fafafa"></div>'
    page(name, window('Компьютерный_магазин : база данных — Access', tabs(TABS_MAIN, 'Создание', g('tab')), rib, body))

# ------------------------------------------------------------------ 03 конструктор таблиц
def table_design_ribbon(n_key=None, n_idx=None):
    return (grp('Режимы', bb('Режим', '#5b84b1', '▦')) +
            grp('Сервис', bb('Ключевое поле', '#f3d36b', '🔑', n_key) + bb('Построитель', '#888', '⚙') + bb('Проверить правила', '#888', '✓') +
                sm([('Вставить строки', None), ('Удалить строки', None), ('Изменить подстановки', None)])) +
            grp('Показать или скрыть', bb('Страница свойств', '#888', '☰') + bb('Индексы', '#d97a00', '⚡', n_idx)) +
            grp('События полей, записей и таблиц', bb('Создать макросы данных', '#888', '▶')) +
            grp('Связи', bb('Зависимости объектов', '#888', '⇄')))

def props(rows, hl=None, title='Свойства поля'):
    s = (f'<div style="border-top:1px solid #bbb;background:#f7f7f7;padding:6px 8px 10px"><div style="font-weight:600;margin-bottom:4px">{title}</div>'
         '<div style="display:flex;gap:2px;margin-bottom:-1px"><div style="border:1px solid #bbb;border-bottom-color:#fff;background:#fff;padding:2px 12px">Общие</div>'
         '<div style="border:1px solid #ccc;padding:2px 12px;color:#666">Подстановка</div></div>'
         '<table class="g" style="width:620px;background:#fff">')
    for k, v in rows:
        n = (hl or {}).get(k)
        s += f'<tr><td style="width:220px">{k}</td><td class="{"hl" if n else ""}">{badge(n)}{v}</td></tr>'
    return s + '</table></div>'

def s03():
    types = ['Короткий текст', 'Длинный текст', 'Числовой', 'Дата и время', 'Денежный', 'Счётчик', 'Логический', 'Объект OLE', 'Гиперссылка', 'Вложение', 'Вычисляемый', 'Мастер подстановок...']
    lst = '<div class="list" style="left:0;top:24px;width:190px">' + ''.join(f'<div class="{"on" if t == "Короткий текст" else ""}">{t}</div>' for t in types) + '</div>'
    grid = ('<table class="g" style="width:880px;margin:8px">'
            '<tr><th class="rs"></th><th style="width:240px">Имя поля</th><th style="width:200px">Тип данных</th><th>Описание (необязательно)</th></tr>'
            '<tr><td class="rs hl">' + badge(4) + '<span style="font-size:11px">🔑</span></td><td>Код_категории</td><td>Счётчик</td><td></td></tr>'
            '<tr><td class="rs">▸</td><td class="hl">' + badge(1) + 'Название</td><td class="sel" style="position:relative">Короткий текст<span class="dd hl">' + badge(2) + '▼</span>' + lst + '</td><td></td></tr>'
            + ''.join('<tr><td class="rs"></td><td></td><td></td><td></td></tr>' for _ in range(10)) + '</table>')
    pr = props([('Размер поля', '50'), ('Формат поля', ''), ('Маска ввода', ''), ('Подпись', ''), ('Значение по умолчанию', ''), ('Правило проверки', ''),
                ('Текст проверки', ''), ('Обязательное поле', 'Да'), ('Индексированное поле', 'Да (Совпадения не допускаются)')], {'Размер поля': 3})
    work = '<div class="work"><div class="doctabs"><div class="doctab">Таблица1</div></div>' + grid + pr + '</div>'
    body = nav([('Таблицы', [])]) + work
    page('03_konstruktor_tablic', window('Компьютерный_магазин : база данных — Access', tabs(TABS_MAIN + ['Конструктор'], 'Конструктор'), table_design_ribbon(5), body, ctx='Работа с таблицами'))

# ------------------------------------------------------------------ 04 сохранение
def s04(name='04_sohranenie', label='Имя таблицы:', value='Категории'):
    d = ('<div class="dlg" style="position:relative;width:380px"><div class="dt"><span>Сохранение</span><span>? ✕</span></div>'
         f'<div class="dc"><div style="margin-bottom:4px">{label}</div><div class="inp hl" style="width:100%">{badge(1)}{value}</div>'
         f'<div style="text-align:right;margin-top:14px"><span class="btn def hl">{badge(2)}ОК</span><span class="btn">Отмена</span></div></div></div>')
    page(name, d)

# ------------------------------------------------------------------ 05 мастер подстановок
def wizard(title, inner, w=640, n_next=None, n_done=None, next_label='Далее >'):
    return (f'<div class="dlg" style="position:relative;width:{w}px"><div class="dt"><span>{title}</span><span>✕</span></div><div class="dc">{inner}'
            f'<div style="text-align:right;margin-top:16px;border-top:1px solid #ccc;padding-top:10px"><span class="btn">Отмена</span><span class="btn">&lt; Назад</span>'
            f'<span class="btn{H(n_next)}">{badge(n_next)}{next_label}</span><span class="btn{H(n_done)}">{badge(n_done)}Готово</span></div></div></div>')

def movebtns(nums):
    lab = ['&gt;', '&gt;&gt;', '&lt;', '&lt;&lt;']
    return ('<div style="display:flex;flex-direction:column;gap:8px;justify-content:center">' +
            ''.join(f'<span class="btn{H(nums.get(l))}" style="min-width:44px;padding:2px 8px;margin:0">{badge(nums.get(l))}{l}</span>' for l in lab) + '</div>')

def s05a():
    inner = ('<div style="display:flex;gap:14px"><div style="width:120px;height:150px;background:#e4e9f0;border:1px solid #aab"></div><div style="flex:1">'
             '<p style="margin:0 0 10px">Значения каких полей нужно включить в столбец подстановки? Отобранные поля станут столбцами в объекте «столбец подстановки».</p>'
             '<div style="display:flex;gap:12px"><div><div>Доступные поля:</div><div class="lb" style="width:170px;height:140px"></div></div>'
             + movebtns({'&gt;&gt;': 1}) +
             '<div><div>Выбранные поля:</div><div class="lb" style="width:170px;height:140px"><div>Код_категории</div><div>Название</div></div></div></div></div></div>')
    page('05a_podstanovka_polya', wizard('Создание подстановки', inner, n_next=2))

def s05b():
    inner = ('<div style="display:flex;gap:14px"><div style="width:120px;height:170px;background:#e4e9f0;border:1px solid #aab"></div><div style="flex:1">'
             '<p style="margin:0 0 6px">Задайте подпись, которую содержит столбец подстановки:</p><div class="inp" style="width:240px">Код_категории</div>'
             '<p style="margin:14px 0 6px">Включить проверку целостности данных между этими таблицами?</p>'
             '<div class="hl" style="position:relative;display:inline-block;padding:2px 4px">' + badge(1) + '<span class="cb">✓</span>Включить проверку целостности данных</div>'
             '<div style="margin:8px 0 0 22px"><div><span class="rb"></span>Каскадное удаление</div>'
             '<div class="hl" style="position:relative;display:inline-block;margin-top:5px;padding:1px 4px">' + badge(2) + '<span class="rb on"></span>Ограничить удаление</div></div>'
             '<p style="margin:12px 0 0"><span class="cb"></span>Разрешить несколько значений</p></div></div>')
    page('05b_podstanovka_gotovo', wizard('Создание подстановки', inner, n_done=3))

# ------------------------------------------------------------------ 06 индексы
def s06():
    t = ('<table class="g" style="width:600px;background:#fff"><tr><th class="rs"></th><th style="width:220px">Индекс</th><th style="width:190px">Имя поля</th><th>Порядок сортировки</th></tr>'
         '<tr><td class="rs" style="font-size:11px">🔑</td><td>PrimaryKey</td><td>Код_строки</td><td>По возрастанию</td></tr>'
         '<tr><td class="rs">▸</td><td class="hl">' + badge(1) + 'Одна_категория_в_заказе</td><td class="hl">' + badge(2) + 'Код_заказа</td><td>По возрастанию</td></tr>'
         '<tr><td class="rs"></td><td style="background:#fffbe0"><i style="color:#999">(пусто!)</i></td><td class="hl">' + badge(3) + 'Код_категории</td><td>По возрастанию</td></tr>'
         '<tr><td class="rs"></td><td></td><td></td><td></td></tr><tr><td class="rs"></td><td></td><td></td><td></td></tr></table>'
         '<div style="display:flex;gap:16px;margin-top:10px"><div style="width:280px"><div style="font-weight:600;margin-bottom:4px">Свойства индекса</div>'
         '<table class="g" style="width:280px;background:#fff"><tr><td>Ключевое поле</td><td>Нет</td></tr><tr><td>Уникальный индекс</td><td class="hl">' + badge(4,'r') + 'Да</td></tr>'
         '<tr><td>Пропуск пустых полей</td><td>Нет</td></tr></table></div>'
         '<div style="color:#555;font-size:12px;padding:24px 0 0 30px">Уникальный индекс — каждое значение<br>(здесь — пара Код_заказа + Код_категории)<br>может встретиться только один раз.</div></div>')
    page('06_indeksy', f'<div class="dlg" style="position:relative;width:640px"><div class="dt"><span>Индексы: Состав_заказа</span><span>✕</span></div><div class="dc">{t}</div></div>')

# ------------------------------------------------------------------ 07 ввод данных с подстановкой
def s07():
    rows = [(1, 'Ryzen 5 5600', 'Процессоры', 'AMD', '9 500,00 ₽'), (2, 'Ryzen 7 5700X', 'Процессоры', 'AMD', '14 500,00 ₽'), (3, 'Core i5-12400F', 'Процессоры', 'Intel', '11 000,00 ₽')]
    lst = '<div class="list" style="left:0;top:24px;width:200px">' + ''.join(f'<div class="{"on" if c == "Материнские платы" else ""}">{c}</div>' for c in ['Блоки питания', 'Видеокарты', 'Корпуса', 'Материнские платы', 'Накопители', 'Оперативная память', 'Процессоры']) + '</div>'
    t = ('<table class="g" style="margin:8px;width:900px"><tr><th class="rs"></th><th>Код_комплектующего ▾</th><th>Модель ▾</th><th style="width:200px">Код_категории ▾</th><th>Код_производителя ▾</th><th>Цена ▾</th></tr>'
         + ''.join(f'<tr><td class="rs"></td><td style="text-align:right">{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td style="text-align:right">{e}</td></tr>' for a, b, c, d, e in rows) +
         '<tr><td class="rs">✎</td><td style="text-align:right">4</td><td class="hl">' + badge(1,'c') + 'B550M PRO-VDH</td><td class="sel" style="position:relative">Материнские платы<span class="dd hl">' + badge(2) + '▼</span>' + lst + '</td><td></td><td></td></tr>'
         '<tr><td class="rs">*</td><td style="text-align:right;color:#888">(№)</td><td></td><td></td><td></td><td></td></tr>'
         + ''.join('<tr><td class="rs" style="border:none"></td><td style="border:none"></td></tr>' for _ in range(6)) + '</table>'
         '<div style="margin:0 8px 8px;font-size:12px;color:#444;border-top:1px solid #ccc;padding-top:4px">Запись: ◂◂ ◂ 4 из 4 ▸ ▸▸ ▸*</div>')
    body = nav([('Таблицы', ['Категории', 'Клиенты', 'Комплектующие', 'Производители'])], {'Комплектующие': None}) + '<div class="work"><div class="doctabs"><div class="doctab">Комплектующие</div></div>' + t + '</div>'
    rib = grp('Режимы', bb('Режим', '#5b84b1', '▦')) + grp('Буфер обмена', bb('Вставить', '#888', '📋')) + grp('Сортировка и фильтр', bb('Фильтр', '#888', '▽')) + grp('Записи', bb('Создать', '#888', '+') + bb('Сохранить', '#888', '💾') + bb('Удалить', '#888', '✕'))
    page('07_vvod_dannyh', window('Компьютерный_магазин : база данных — Access', tabs(TABS_MAIN, 'Главная'), rib, body))

# ------------------------------------------------------------------ 08 схема данных
REL_TABLES = {
    'Категории': (30, 40, ['Код_категории', 'Название']),
    'Производители': (30, 250, ['Код_производителя', 'Название', 'Страна', 'Номер_договора', 'Дата_договора']),
    'Комплектующие': (280, 130, ['Код_комплектующего', 'Модель', 'Код_категории', 'Код_производителя', 'Цена']),
    'Состав_заказа': (540, 130, ['Код_строки', 'Код_заказа', 'Код_категории', 'Код_комплектующего']),
    'Заказы': (800, 40, ['Код_заказа', 'Дата_заказа', 'Код_клиента']),
    'Клиенты': (800, 250, ['Код_клиента', 'Фамилия', 'Имя', 'Телефон']),
}
def relcanvas(width, height, lines, extra='', tables=REL_TABLES, tw=170, hlf=None, sides=None):
    s = f'<div style="position:relative;width:{width}px;height:{height}px;background:#fff">'
    for name, (x, y, fs) in tables.items():
        s += f'<div class="tb" style="left:{x}px;top:{y}px;width:{tw}px"><div class="th">{name}</div>'
        for i, f in enumerate(fs):
            n = (hlf or {}).get((name, f))
            key = '<span style="font-size:10px">🔑 </span>' if i == 0 else '<span style="visibility:hidden;font-size:10px">🔑 </span>'
            s += f'<div class="{"hl" if n else ""}">{badge(n, (sides or {}).get((name, f), "l"))}{key}{f}</div>'
        s += '</div>'
    s += f'<svg style="position:absolute;left:0;top:0;z-index:4" width="{width}" height="{height}">{lines}</svg>{extra}</div>'
    return s

def fy(t, f, tables=REL_TABLES, tw=170):
    x, y, fs = tables[t]; i = fs.index(f); return x, x + tw, y + 24 + 18 * i + 9

def relline(a, b, tables=REL_TABLES, tw=170, color='#333', dash=''):
    xa1, xa2, ya = fy(*a, tables=tables, tw=tw); xb1, xb2, yb = fy(*b, tables=tables, tw=tw)
    if abs(xa1 - xb1) < 10:
        x1, x2, s1, s2 = xa2, xb2, 1, 1; mx = xa2 + 26
    elif xa2 < xb1: x1, x2, s1, s2 = xa2, xb1, 1, -1; mx = (x1 + x2) / 2
    else: x1, x2, s1, s2 = xa1, xb2, -1, 1; mx = (x1 + x2) / 2
    d = f'M{x1},{ya} H{mx} V{yb} H{x2}'
    st = f'stroke-dasharray="{dash}"' if dash else ''
    lab = (f'<text x="{x1+s1*6-(6 if s1<0 else 0)}" y="{ya-4}" font-size="13" font-weight="bold" fill="{color}">1</text>'
           f'<text x="{x2+s2*6-(12 if s2<0 else 0)}" y="{yb-4}" font-size="15" font-weight="bold" fill="{color}">∞</text>') if not dash else ''
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" {st}/>{lab}'

def s08a():
    L = (relline(('Категории', 'Код_категории'), ('Комплектующие', 'Код_категории')) +
         relline(('Производители', 'Код_производителя'), ('Комплектующие', 'Код_производителя')) +
         relline(('Комплектующие', 'Код_комплектующего'), ('Состав_заказа', 'Код_комплектующего')) +
         relline(('Клиенты', 'Код_клиента'), ('Заказы', 'Код_клиента')))
    # Категории -> Состав_заказа.Код_категории поверху
    x1, x2, y = fy('Категории', 'Код_категории'); a1, a2, b = fy('Состав_заказа', 'Код_категории')
    L += f'<path d="M{x2},{y} H{x2+30} V18 H{a1-20} V{b} H{a1}" fill="none" stroke="#333" stroke-width="2"/><text x="{a1-16}" y="{b-4}" font-size="15" font-weight="bold">∞</text>'
    # красная стрелка перетаскивания
    x1, x2, ya = fy('Заказы', 'Код_заказа'); a1, a2, yb = fy('Состав_заказа', 'Код_заказа')
    L += (f'<defs><marker id="ar" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#e8000b"/></marker></defs>'
          f'<path d="M{x1+20},{ya} C{x1-60},{ya} {a2+80},{yb} {a2+4},{yb}" fill="none" stroke="#e8000b" stroke-width="3" stroke-dasharray="8,5" marker-end="url(#ar)"/>')
    extra = '<div class="note" style="left:745px;top:118px">зажми и перетащи</div>'
    c = relcanvas(1000, 400, L, extra, hlf={('Заказы', 'Код_заказа'): 1, ('Состав_заказа', 'Код_заказа'): 2}, sides={('Состав_заказа', 'Код_заказа'): 'c'})
    rib = (grp('Сервис', bb('Изменить связи', '#888', '✎') + bb('Очистить макет', '#888', '✕') + bb('Отчет по схеме данных', '#888', '▤')) +
           grp('Связи', bb('Добавить таблицу', '#5b84b1', '+') + bb('Прямые связи', '#888', '⇄') + bb('Все связи', '#888', '⇄') + bb('Закрыть', '#c33', '✕')))
    body = '<div class="work"><div class="doctabs"><div class="doctab">Схема данных</div></div>' + c + '</div>'
    page('08a_shema_peretaschi', window('Компьютерный_магазин : база данных — Access', tabs(TABS_MAIN + ['Конструктор связей'], 'Конструктор связей'), rib, body, width=1040, ctx='Работа со связями'))

def s08b():
    d = ('<div class="dlg" style="position:relative;width:560px"><div class="dt"><span>Изменение связей</span><span>? ✕</span></div><div class="dc" style="display:flex;gap:14px"><div style="flex:1">'
         '<table class="g" style="width:100%;background:#fff"><tr><th>Таблица/запрос:</th><th>Связанная таблица/запрос:</th></tr><tr><td>Заказы</td><td>Состав_заказа</td></tr>'
         '<tr><td>Код_заказа</td><td>Код_заказа</td></tr><tr><td>&nbsp;</td><td></td></tr></table>'
         '<div style="margin-top:12px"><div class="hl" style="position:relative;display:inline-block;padding:2px 4px">' + badge(1) + '<span class="cb">✓</span>Обеспечение целостности данных</div></div>'
         '<div style="margin:8px 0 0 0"><div class="hl" style="position:relative;display:inline-block;padding:2px 4px">' + badge(2) + '<span class="cb">✓</span>каскадное обновление связанных полей</div></div>'
         '<div style="margin:8px 0 0 0"><div class="hl" style="position:relative;display:inline-block;padding:2px 4px">' + badge(3) + '<span class="cb">✓</span>каскадное удаление связанных записей</div></div>'
         '<div style="margin-top:14px">Тип отношения: &nbsp;&nbsp;<b>один-ко-многим</b></div></div>'
         '<div style="display:flex;flex-direction:column;gap:8px"><span class="btn def hl">' + badge(4) + 'Создать</span><span class="btn">Отмена</span><span class="btn">Объединение...</span><span class="btn">Новое...</span></div></div></div>')
    page('08b_izmenenie_svyazey', d)

# ------------------------------------------------------------------ 09 конструктор запросов
def s09():
    QT = {'Клиенты': (20, 20, ['Код_клиента', 'Фамилия', 'Имя']), 'Заказы': (210, 20, ['Код_заказа', 'Дата_заказа', 'Код_клиента']),
          'Состав_заказа': (400, 20, ['Код_строки', 'Код_заказа', 'Код_категории', 'Код_комплектующего']), 'Комплектующие': (610, 20, ['Код_комплектующего', 'Модель', 'Код_категории', 'Цена'])}
    L = (relline(('Клиенты', 'Код_клиента'), ('Заказы', 'Код_клиента'), QT, 160) + relline(('Заказы', 'Код_заказа'), ('Состав_заказа', 'Код_заказа'), QT, 160) +
         relline(('Комплектующие', 'Код_комплектующего'), ('Состав_заказа', 'Код_комплектующего'), QT, 160))
    top = relcanvas(1000, 130, L, '<div class="note" style="left:775px;top:96px">двойной щелчок по полю</div>', QT, 160, hlf={('Комплектующие', 'Цена'): 1})
    cols = [('Код_заказа', 'Заказы', 'Группировка', 'по возрастанию', '✓'), ('Дата_заказа', 'Заказы', 'Группировка', '', '✓'), ('Фамилия', 'Клиенты', 'Группировка', '', '✓'),
            ('Позиций: Код_строки', 'Состав_заказа', 'Count', '', '✓'), ('Сумма_заказа: Цена', 'Комплектующие', 'Sum', '', '✓')]
    rows = ['Поле:', 'Имя таблицы:', 'Групповая операция:', 'Сортировка:', 'Вывод на экран:', 'Условие отбора:', 'или:']
    g = '<table class="g" style="margin:0 8px 8px;background:#fff">'
    for ri, r in enumerate(rows):
        g += f'<tr><td style="background:#f2f2f2;width:150px;font-weight:600">{r}</td>'
        for ci, c in enumerate(cols):
            v = {0: c[0], 1: c[1], 2: c[2], 3: c[3], 4: f'<span class="cb">✓</span>'}.get(ri, '')
            cls, b = '', ''
            if ri == 2 and ci == 4: cls, b = 'hl sel', badge(3); v += '<span class="dd">▼</span>'
            if ri == 2: cls = cls or 'sel'
            g += f'<td class="{cls}" style="width:165px">{b}{v}</td>'
        g += '<td style="width:120px"></td></tr>'
    g += '</table>'
    rib = (grp('Результаты', bb('Режим', '#5b84b1', '▦') + bb('Выполнить', '#c33', '!', 4)) +
           grp('Тип запроса', bb('Выборка', '#6d8f3c', '▦') + bb('Создание таблицы', '#888', '+') + bb('Добавление', '#888', '+') + bb('Обновление', '#888', '✎') + bb('Перекрестный', '#888', '#') + bb('Удаление', '#888', '✕')) +
           grp('Настройка запроса', bb('Добавить таблицу', '#5b84b1', '+')) +
           grp('Показать или скрыть', bb('Итоги', '#444', 'Σ', 2) + bb('Параметры', '#888', '[ ]', 5) + sm([('Страница свойств', None), ('Имена таблиц', None)])))
    body = '<div class="work"><div class="doctabs"><div class="doctab">Запрос1</div></div>' + top + '<div style="height:6px;background:#ddd;border-top:1px solid #bbb;border-bottom:1px solid #bbb;margin-bottom:6px"></div>' + g + '</div>'
    page('09_konstruktor_zaprosov', window('Компьютерный_магазин : база данных — Access', tabs(TABS_MAIN + ['Конструктор запросов'], 'Конструктор запросов'), rib, body, width=1140, ctx='Работа с запросами'))

def s10():
    d = ('<div class="dlg" style="position:relative;width:320px"><div class="dt"><span>Введите значение параметра</span><span>? ✕</span></div>'
         '<div class="dc"><div style="margin-bottom:6px">Начало периода</div><div class="inp hl" style="width:100%">' + badge(1) + '01.10.2026</div>'
         '<div style="text-align:right;margin-top:14px"><span class="btn def hl">' + badge(2) + 'ОК</span><span class="btn">Отмена</span></div></div></div>')
    p = ('<div class="dlg" style="position:relative;width:420px;margin-left:30px"><div class="dt"><span>Параметры запроса</span><span>? ✕</span></div>'
         '<div class="dc"><table class="g" style="width:100%;background:#fff"><tr><th>Параметр</th><th>Тип данных</th></tr>'
         '<tr><td>Начало периода</td><td>Дата и время</td></tr><tr><td>Конец периода</td><td>Дата и время</td></tr><tr><td>&nbsp;</td><td></td></tr></table>'
         '<div style="text-align:right;margin-top:12px"><span class="btn def">ОК</span><span class="btn">Отмена</span></div></div></div>')
    page('10_parametr', f'<div style="display:flex;align-items:flex-start">{p}<div style="width:30px"></div>{d}</div>')

def s10r():
    rows = [(1, '05.09.2026', 'Петров', 5, '59 200,00 ₽'), (2, '18.09.2026', 'Смирнова', 4, '52 700,00 ₽'), (3, '02.10.2026', 'Кузнецов', 4, '61 700,00 ₽'),
            (4, '20.10.2026', 'Волкова', 3, '19 900,00 ₽'), (5, '06.11.2026', 'Соколов', 3, '40 900,00 ₽'), (6, '19.11.2026', 'Петров', 2, '13 700,00 ₽')]
    t = ('<table class="g" style="margin:8px;background:#fff"><tr><th class="rs"></th><th>Код_заказа</th><th>Дата_заказа</th><th>Фамилия</th><th>Позиций</th><th>Сумма_заказа</th></tr>'
         + ''.join(f'<tr><td class="rs"></td><td style="text-align:right">{a}</td><td style="text-align:right">{b}</td><td>{c}</td><td style="text-align:right">{d}</td><td style="text-align:right">{e}</td></tr>' for a, b, c, d, e in rows) + '</table>')
    page('10r_rezultat', f'<div class="win" style="width:560px"><div class="doctabs"><div class="doctab">Стоимость_заказов</div></div>{t}<div style="margin:0 8px 8px;font-size:12px">Запись: ◂◂ ◂ 1 из 6 ▸ ▸▸</div></div>')

# ------------------------------------------------------------------ 11 мастер форм
def s11a():
    sel = ['Код_заказа', 'Дата_заказа', 'Код_клиента', 'Код_категории', 'Код_комплектующего']
    inner = ('<div style="display:flex;gap:14px"><div style="width:110px;height:150px;background:#e4e9f0;border:1px solid #aab"></div><div style="flex:1">'
             '<div style="font-size:15px;margin-bottom:8px">Выберите поля для формы.</div>'
             '<div>Таблицы и запросы</div><div class="inp hl" style="width:260px">' + badge(1) + 'Таблица: Состав_заказа<span class="dd">▼</span></div>'
             '<div style="display:flex;gap:12px;margin-top:10px"><div><div>Доступные поля:</div><div class="lb" style="width:170px;height:130px"><div>Код_строки</div><div>Код_заказа</div>'
             '<div class="sel">Код_категории</div></div></div>' + movebtns({'&gt;': 2}) +
             '<div><div>Выбранные поля:</div><div class="lb" style="width:190px;height:130px">' + ''.join(f'<div>{s}</div>' for s in sel[:4]) + '</div></div></div></div></div>')
    page('11a_master_form', wizard('Создание форм', inner, w=660, n_next=3))

def s11b():
    inner = ('<div style="display:flex;gap:16px"><div><div style="font-size:15px;margin-bottom:8px">Выберите вид представления данных:</div>'
             '<div class="lb" style="width:200px;height:90px"><div class="sel hl" style="position:relative">' + badge(1) + 'по Заказы</div><div>по Состав_заказа</div><div>по Комплектующие</div></div></div>'
             '<div style="flex:1;border:1px solid #bbb;background:#fff;padding:8px;height:170px"><div>Код_заказа, Дата_заказа, Код_клиента</div>'
             '<div style="border:1px solid #888;margin-top:8px;padding:6px;height:110px;background:#f7f7f7">Код_категории, Код_комплектующего, Цена</div></div></div>'
             '<div style="margin-top:14px"><span class="hl" style="position:relative;padding:2px 4px">' + badge(2) + '<span class="rb on"></span>Подчиненные формы</span>&nbsp;&nbsp;&nbsp;&nbsp;<span class="rb"></span>Связанные формы</div>')
    page('11b_master_form_vid', wizard('Создание форм', inner, w=660, n_next=3))

def s12():
    rows = [('Процессоры', 'Ryzen 5 5600', '9 500,00 ₽'), ('Материнские платы', 'B550M PRO-VDH', '8 900,00 ₽'), ('Оперативная память', 'FURY Beast 16 ГБ DDR4', '3 900,00 ₽'),
            ('Видеокарты', 'GeForce RTX 3060 Ti Dual', '32 000,00 ₽'), ('Блоки питания', 'PK700D 700 Вт', '4 900,00 ₽')]
    sub = ('<div style="border:1px solid #888;background:#fff;margin-top:8px"><table class="g" style="width:100%"><tr><th>Код_категории</th><th>Код_комплектующего</th><th>Цена</th></tr>'
           + ''.join(f'<tr><td>{a}</td><td>{b}</td><td style="text-align:right">{c}</td></tr>' for a, b, c in rows) +
           '<tr><td style="color:#888">*</td><td></td><td></td></tr></table>'
           '<div style="text-align:right;padding:6px 10px;border-top:1px solid #bbb;background:#f6f6f6"><span class="hl" style="position:relative;padding:2px 6px">' + badge(2) + '<b>Итого: 59 200,00 ₽</b></span></div>'
           '<div style="font-size:11.5px;padding:3px 6px;border-top:1px solid #ccc">Запись: ◂◂ ◂ 1 из 5 ▸ ▸▸ ▸*</div></div>')
    f = ('<div style="padding:14px 18px;background:#fff"><div style="font-size:22px;color:#a4373a;margin-bottom:10px">Заказы</div>'
         '<table style="font-size:13px;border-spacing:0 6px"><tr><td style="width:120px">Код_заказа</td><td><div class="inp" style="width:120px">1</div></td></tr>'
         '<tr><td>Дата_заказа</td><td><div class="inp" style="width:120px">05.09.2026</div></td></tr>'
         '<tr><td>Код_клиента</td><td><div class="inp hl" style="width:200px">' + badge(1) + 'Петров<span class="dd">▼</span></div></td></tr></table>'
         '<div style="margin-top:6px">Состав_заказа</div>' + sub + '</div>'
         '<div style="font-size:12px;padding:4px 10px;border-top:1px solid #aaa;background:#eee;position:relative">Запись: ◂◂ ◂ 1 из 6 ▸ ▸▸ '
         '<span class="hl" style="position:relative;padding:0 4px">' + badge(3,'r') + '▸* (новая запись)</span></div>')
    page('12_forma', f'<div class="win" style="width:640px"><div class="doctabs"><div class="doctab">Заказы</div></div>{f}</div>')

def s13a():
    t = ('<table class="g" style="background:#fff"><tr><th>Поле</th><th>Sum</th><th>Avg</th><th>Min</th><th>Max</th></tr>'
         '<tr><td>Продано_шт</td><td class="hl">' + badge(1,'r') + '<span class="cb">✓</span></td><td><span class="cb"></span></td><td><span class="cb"></span></td><td><span class="cb"></span></td></tr>'
         '<tr><td>Сумма_продаж</td><td class="hl">' + badge(2,'r') + '<span class="cb">✓</span></td><td><span class="cb"></span></td><td><span class="cb"></span></td><td><span class="cb"></span></td></tr></table>'
         '<div style="margin-top:10px"><span class="rb on"></span>данные и итоги &nbsp;&nbsp; <span class="rb"></span>только итоги</div>')
    page('13a_itogi', f'<div class="dlg" style="position:relative;width:440px"><div class="dt"><span>Итоги</span><span>✕</span></div><div class="dc"><div style="margin-bottom:8px">Какие итоговые значения необходимо вычислить?</div>{t}'
         '<div style="text-align:right;margin-top:14px"><span class="btn def hl">' + badge(3) + 'ОК</span><span class="btn">Отмена</span></div></div></div>')

def s13b():
    rows = [('Видеокарты', 4, '126 500,00 ₽'), ('Процессоры', 4, '44 500,00 ₽'), ('Накопители', 4, '22 400,00 ₽'), ('Оперативная память', 4, '22 200,00 ₽'),
            ('Материнские платы', 2, '18 700,00 ₽'), ('Блоки питания', 2, '9 500,00 ₽'), ('Корпуса', 1, '4 300,00 ₽')]
    t = ('<div style="padding:24px 34px;background:#fff;width:640px"><div style="font-size:24px;color:#a4373a">Продажи по категориям за период</div>'
         '<div style="color:#555;margin:4px 0 16px">с 01.09.2026 по 30.11.2026</div>'
         '<table style="width:100%;border-collapse:collapse;font-size:13px"><tr style="border-bottom:2px solid #a4373a"><td style="padding:4px 0;font-weight:600">Сумма_продаж</td><td style="font-weight:600">Категория</td><td style="font-weight:600;text-align:right">Продано_шт</td></tr>'
         + ''.join(f'<tr style="border-bottom:1px solid #eee"><td style="padding:4px 0">{c}</td><td>{a}</td><td style="text-align:right">{b}</td></tr>' for a, b, c in rows) +
         '<tr style="border-top:2px solid #333"><td style="padding:6px 0;font-weight:bold">248 100,00 ₽</td><td><b>Итого</b></td><td style="text-align:right"><b>21</b></td></tr></table>'
         '<div style="color:#888;font-size:11px;margin-top:30px;display:flex;justify-content:space-between"><span>3 декабря 2026 г.</span><span>Страница 1 из 1</span></div></div>')
    page('13b_otchet', f'<div class="win" style="display:inline-block;background:#ddd;padding:14px">{t}</div>')

s01(); s02('02a_sozdanie_konstruktor_tablic', {'tab': 1, 'kt': 2})
s02('02b_sozdanie_konstruktor_zaprosov', {'tab': 1, 'kz': 2, '_nav': [('Таблицы', ['Категории', 'Клиенты', 'Заказы', 'Комплектующие', 'Производители', 'Состав_заказа'])]})
s02('02c_sozdanie_master_form', {'tab': 1, 'mf': 2, '_nav': [('Таблицы', ['Категории', 'Клиенты', 'Заказы']), ('Запросы', ['Стоимость_заказов'])]})
s02('02d_sozdanie_otchet', {'tab': 2, 'ot': 3, 'mo': None, '_nav': [('Запросы', ['Популярные_модели', 'Продажи_по_категориям', 'Продажи_по_месяцам'])], '_navhl': {'Популярные_модели': 1}})
s03(); s04(); s05a(); s05b(); s06(); s07(); s08a(); s08b(); s09(); s10(); s10r(); s11a(); s11b(); s12(); s13a(); s13b()
s02('02e_sozdanie_master_otchetov', {'tab': 1, 'mo': 2, '_nav': [('Запросы', ['Продажи_по_категориям'])]})
print('ok')
