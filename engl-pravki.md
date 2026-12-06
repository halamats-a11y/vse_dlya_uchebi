# Правки препода — Engl_Ucheb (тренажёр английских слов)

Записано 17.11.2026. **Делаем, когда автор будет дома** — до команды «делай» ничего не трогать.
Репозиторий: halamats-a11y/Engl_Ucheb (токен №3). Сейчас в main один коммит da1efb2.

---

## Текст препода (как прислал)

> Создай в Git новую ветку для исправления косяков.
>
> В новой ветке:
> 1. Вынеси бизнеслогику из main_window.py в отдельный сервис.
> 2. В файлах quiz_tab.py и vocabulary_tab.py встречаются блоки CSS-стилей (например, DIALOG_STYLE, LIGHT_MSG_STYLE). Также настройки «Цели дня» (количество слов) зашиты прямо в коде main_window.py. Это надо вынести. И в принципе почистить View от стилей.
> 3. Убрать дублирование: В vocabulary_tab.py метод manual_save вызывает сохранение дважды.
> 4. Refactoring: Попробовать внедрить паттерн «Сигналы» (Signals) в PyQt5, чтобы вкладки не дергали main_window напрямую, а просто сообщали о событиях.
>
> База данных сделана отлично. Разберись как она сделана и выучи промты которыми пользовался или сохрани их где-то.
>
> Пока молодец.
>
> 1. Приведение кода к стандарту PEP 8
> Развернуть однострочные выражения с ; в стандартные блоки Python в файлах app_controller.py, db/connection.py, db/repository.py и test_database.py.
> До:
> ```python
> def show_login(self):
>     self.login_window=LoginWindow(self.on_login,self.users,self.sessions); self.login_window.show()
> ```
> После:
> ```python
> def show_login(self):
>     self.login_window = LoginWindow(self.on_login, self.users, self.sessions)
>     self.login_window.show()
> ```
>
> 2. Создание файла конфигурации config.py
> Вынести все настройки приложения в отдельный модуль config.py:
> ```python
> # config.py
> DAILY_WORDS_TARGET = 5
> DAILY_TESTS_TARGET = 1
> QUIZ_TIMED_SECONDS = 60
> QUIZ_DEFAULT_QUESTION_COUNT = 10
> MIN_VOCABULARY_FOR_QUIZ = 4
> ```
> Это избавит проект от импорта констант из views/main_window.py в views/progress_tab.py.
>
> 3. Ослабление связности (Decoupling)
> Вместо прямой записи во внутренние словари главного окна из GUI-вкладок (self.main.user_progress['total_answers'] += 1):
> - Добавить методы обновления в слой бизнес-логики/репозитория (например, progress_repo.record_quiz_answer(user_id, is_correct)).
> - Использовать Сигналы и Слоты PyQt5 (pyqtSignal) для уведомления главного окна об изменениях на вкладках.
>
> 4. Транзакции в БД
> Обернуть мульти-запросы в репозитории в контекстные менеджеры with self.c:
> ```python
> def create(self, username, password):
>     if self.exists(username):
>         raise UserExistsError(username)
>     now = datetime.now().isoformat()
>     with self.c:  # Автоматический COMMIT при успехе или ROLLBACK при ошибке
>         cur = self.c.execute(
>             'INSERT INTO users(username, username_norm, password_hash, created_at) VALUES(?,?,?,?)',
>             (username, username.strip().lower(), hash_password(password), now)
>         )
>         self.c.execute('INSERT INTO user_progress(user_id) VALUES(?)', (cur.lastrowid,))
>     return self.get_by_id(cur.lastrowid)
> ```
>
> 5. Мелкие исправления в GUI
> - В VocabularyTab.manual_save() убрать дублирующийся вызов self.main.save_progress().
> - В FlashcardsTab убрать неиспользуемый метод _load_icon() или задействовать его для отображения иконки.

---

## Решения автора
- **_load_icon НЕ ТРОГАТЬ.** Метод рабочий, автор просто не скинул преподу саму иконку.

## Что нашёл в коде (17.11)
- Вкладки обращаются к главному окну напрямую ~40 раз (`self.main.vocabulary`, `self.main.user_progress[...] += 1`, `self.main.save_progress()`, `update_progress_stats`, `mark_word_learned`, `start/finish_quiz_session`). Больше всего — quiz_tab.py и progress_tab.py.
- `setStyleSheet` ~130 раз в 8 файлах: progress_tab 38, quiz_tab 32, flashcards_tab 20, welcome_dialog 14, main_window 11, vocabulary_tab 11, login_window 4, translator_tab 2. utils/styles.py уже есть (MAIN_WINDOW_STYLES).
- Цель дня: `DAILY_WORDS_TARGET`/`DAILY_TESTS_TARGET` в main_window.py, progress_tab.py:424 импортирует их оттуда.
- quiz_tab.py: 60 секунд (строки ~62 и 247), 10 вопросов (~75 и 227), минимум 4 слова (~233) — числа прямо в коде.
- vocabulary_tab.py:209–210 — `self.main.save_progress()` два раза подряд.
- В main_window.py: серия дней, цель дня, выученные слова, добавление/удаление слов, сессии тестов — всё это бизнес-логика → в сервис.
- Контроллер передаёт `self.progress` в окно дважды (как progress_repo и как quiz_repo). В `finish_quiz` переменная `r` не используется.
- Автотесты: 5 штук, все проходят (`python -m unittest -v`).

## План (по коммиту на каждый пункт)
| # | Что | |
|---|---|---|
| 0 | Новая ветка (имя предложить: `refactoring`) | |
| 1 | PEP 8: развернуть однострочники с `;` в app_controller.py, db/connection.py, db/repository.py, tests/test_database.py | |
| 2 | config.py со всеми настройками; progress_tab и quiz_tab берут числа оттуда | |
| 3 | Транзакции `with self.c:` в репозитории (create, save и др. мульти-запросы) | |
| 4 | Сервис `services/progress_service.py`: серия дней, цель дня, выученные слова, `record_quiz_answer(user_id, is_correct)`, добавление/удаление слов; main_window только вызывает | |
| 5 | Сигналы pyqtSignal: вкладки сообщают «слово выучено», «тест пройден», «словарь изменился» → главное окно ловит и обновляет | |
| 6 | Все стили из views → utils/styles.py (в т.ч. DIALOG_STYLE, LIGHT_MSG_STYLE) | |
| 7 | Убрать двойной save_progress в manual_save. _load_icon не трогать | |
- После правок: старые тесты проходят + новый тест на `record_quiz_answer`; запуск программы без экрана (QT_QPA_PLATFORM=offscreen), открыть все вкладки.
- Exe в Releases останется старым — собрать заново можно только у автора на Windows (PyInstaller), подсказать команду.

## Открытые вопросы (спросить перед «делай»)
1. После правок: залить ветку + Pull Request (предлагаю) / просто ветку / сразу влить в main?
2. Стили: в utils/styles.py (предлагаю, проще) или в отдельные .qss файлы?
3. Шпаргалка «как устроена база» + промты: куда — Google Docs / файл в рабочей папке / не надо? (Настоящих старых промтов нет — можно сделать объяснение базы простыми словами, вопросы препода с ответами и промты, по которым такую базу можно сделать заново.)
