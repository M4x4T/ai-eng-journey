# Неделя 1 · Сессия 1 · venv: как это устроено

**Цель (90 минут):** понять, что такое виртуальное окружение *физически* — папка, конфиг и подмена путей, а не магия.

**Цепочка мыслей:** Python ищет пакеты в `site-packages` → у системного Python одна общая папка → два проекта хотят разные версии одной библиотеки → конфликт → venv даёт каждому проекту свою `site-packages`, а `sys.prefix` показывает, какая сейчас активна.

Команды ниже — для **PowerShell на Windows**. Все команды запускай из папки репозитория `ai-eng-journey`.

## Шаг 0 · Проверка инструментов (5 мин)

```powershell
python --version
git --version
```

Если `python` не найден — попробуй `py --version`. Тогда везде ниже пиши `py` вместо `python`.

## Шаг 1 · Чтение (30 мин)

[Real Python — Python Virtual Environments: A Primer](https://realpython.com/python-virtual-environments-a-primer/), разделы:
1. How Can You Work With a Python Virtual Environment?
2. Why Do You Need Virtual Environments?
3. How Does a Virtual Environment Work?

Пока читаешь, отвечай на вопросы в `notes/week01/venv.md`.

## Шаг 2 · Эксперимент: снаружи venv (5 мин)

```powershell
python exercises/week01-venv/check_env.py
```

Запиши вывод в конспект: `Внутри venv?` должно быть **НЕТ**, `sys.prefix` = `sys.base_prefix`.

## Шаг 3 · Создать venv руками (10 мин)

```powershell
python -m venv .venv
```

Открой папку `.venv` и посмотри, что внутри:
- `pyvenv.cfg` — открой его. Что написано в строке `home`?
- `Scripts\` — тут `python.exe`, `pip.exe`, `Activate.ps1`
- `Lib\site-packages\` — сейчас почти пусто

## Шаг 4 · Активировать и сравнить (10 мин)

```powershell
.\.venv\Scripts\Activate.ps1
python exercises/week01-venv/check_env.py
```

> Если PowerShell пишет, что выполнение скриптов запрещено:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` и снова активируй.

Сравни с выводом шага 2: что изменилось в `sys.prefix`? А `sys.base_prefix`?

## Шаг 5 · Доказать изоляцию (10 мин)

```powershell
pip install requests
python -c "import requests; print(requests.__file__)"
deactivate
python -c "import requests"
```

Внутри venv `requests` лежит в `.venv\Lib\site-packages`. Снаружи — `ModuleNotFoundError` (если он не стоит глобально). Это и есть изоляция.

## Шаг 6 · Git и GitHub (15 мин)

1. Создай **пустой** репозиторий `ai-eng-journey` на GitHub (без README).
2. В PowerShell:

```powershell
git init
git add .
git status          # убедись, что папки .venv НЕТ в списке — её прячет .gitignore
git commit -m "chore: init learning repo, week 1 venv lab"
git branch -M main
git remote add origin https://github.com/M4x4T/ai-eng-journey.git
git push -u origin main
```

## Шаг 7 · Закрыть сессию (5 мин)

- [ ] 10 карточек в `anki/week01.tsv` → импорт в Anki
- [ ] Строка в `LOG.md`
- [ ] `NEXT.md` → «Чт 17.12: прочитать tiangolo Virtual Environments, потом `uv init ai-infra-starter`»
- [ ] `git add . && git commit -m "docs: week 1 venv notes" && git push`

**Готово, когда:** конспект заполнен, 10 карточек в Anki, репозиторий на GitHub.
