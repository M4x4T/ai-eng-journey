# Неделя 1 · Сессия 2 · uv: менеджер проекта вместо ручного venv

**Цель (60 мин):** понять, что `uv` делает то же, что ты вчера делал руками (`venv` + `pip` + список зависимостей), только сам и воспроизводимо. Создать первый проектный репозиторий `ai-infra-starter`.

**Цепочка мыслей:** вчера: `python -m venv` → активация → `pip install` → но *список* зависимостей нигде не записан → другой разработчик не повторит окружение → нужен файл зависимостей (`pyproject.toml`) + точные версии (`uv.lock`) → `uv` ведёт оба файла и сам создаёт `.venv` → `uv run` запускает код в `.venv` **без активации** (ответ на вопрос 5 из вчерашнего конспекта).

> Поздно? **Минимум (25 мин):** шаги 0, 2, 3 и 7. Остальное — в следующую сессию.

Команды — для **PowerShell**.

## Шаг 0 · Разбор вчерашнего (5 мин)

Открой `notes/week01/venv.md`, вопрос 7, и исправь ответ своими словами по подсказке:
- `sys.prefix` и `sys.base_prefix` — это **просто пути**, Python не «смотрит в них по очереди» при импорте.
- При импорте Python идёт по списку **`sys.path`**. В нём есть и стандартная библиотека (`C:\Python314\Lib` — из `base_prefix`), и `site-packages` (из `prefix`).
- Проверь сам: `.\.venv\Scripts\python.exe -c "import sys; print(*sys.path, sep='\n')"`. Какие строки взяты из `.venv`, а какие из `C:\Python314`?

## Шаг 1 · Чтение (10 мин)

1. [FastAPI — Virtual Environments](https://fastapi.tiangolo.com/virtual-environments/) — короткая страница: зачем FastAPI советует `uv`.
2. [uv — Working on projects](https://docs.astral.sh/uv/guides/projects/) — разделы *Creating a new project*, *Project structure*, *Managing dependencies*, *Running commands*.

Вопросы — в `notes/week01/uv.md`.

## Шаг 2 · Установить uv (5 мин)

```powershell
uv --version
```

Если команды нет:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Закрой и заново открой терминал, снова `uv --version`.

## Шаг 3 · Создать проект (10 мин)

Проект — **отдельный** репозиторий рядом с `ai-eng-journey`, не внутри:

```powershell
cd "E:\Repositories\Work Repositories"
uv init ai-infra-starter
cd ai-infra-starter
dir -Force
```

Запиши в конспект: какие файлы создал `uv init`? Есть ли уже `.venv`? Открой `pyproject.toml` и `.python-version` — что в них?

## Шаг 4 · Добавить зависимость (10 мин)

```powershell
uv add requests
dir -Force
```

Что появилось? Открой `pyproject.toml` — как изменилась секция `dependencies`? Открой `uv.lock` (только смотреть, руками не править) — найди там `requests` и его зависимости (`urllib3`, `idna`…). Сравни с тем, что вчера ты видел в `.venv\Lib\site-packages`.

## Шаг 5 · Запуск без активации (10 мин)

Скопируй вчерашний скрипт и запусти через `uv run` (терминал **не** активирован):

```powershell
copy "..\ai-eng-journey\exercises\week01-venv\check_env.py" .
python check_env.py
uv run check_env.py
```

Сравни два вывода. Почему `uv run` попал в `.venv`, хотя ты ничего не активировал?

**Доказательство воспроизводимости:**

```powershell
Remove-Item -Recurse -Force .venv
uv sync
uv run python -c "import requests; print(requests.__version__)"
```

`.venv` удалён и восстановлен из `uv.lock` за секунды — вот зачем lock-файл.

## Шаг 6 · GitHub (5 мин)

1. Создай пустой репозиторий `ai-infra-starter` на GitHub (без README).
2. `git status` — проверь, что `.venv` **нет**, а `uv.lock` **есть**.

```powershell
git add .
git commit -m "chore: init ai-infra-starter with uv"
git branch -M main
git remote add origin https://github.com/M4x4T/ai-infra-starter.git
git push -u origin main
```

## Шаг 7 · Закрыть сессию (5 мин)

- [ ] В `ai-eng-journey/anki/week01.tsv` добавить карточки: **8 по venv (вчерашний долг) + 5 по uv**
- [ ] Строка в `LOG.md` (Дата | Часы | Неделя | Что сделано | Push)
- [ ] `NEXT.md` → одна строка: первое действие следующей сессии
- [ ] В `ai-eng-journey`: `git add . ; git commit -m "docs: week 1 uv notes" ; git push`

**Готово, когда:** `ai-infra-starter` на GitHub с `pyproject.toml` и `uv.lock`, конспект заполнен, карточки в Anki.
