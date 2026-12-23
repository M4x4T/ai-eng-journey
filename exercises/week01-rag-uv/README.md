# Неделя 1 · Сессия 3 · rag-langgraph: Git + ветки на реальном проекте

> **План изменён 22.12 после разведки тутором.** `rag-langgraph` уже на uv (`pyproject.toml`, `uv.lock`, `.python-version` есть с октября), `requirements.txt` нет, так что переводить нечего. Зато:
> 1. проект **не под git**;
> 2. в папке лежит **`.env` с ключами** и нет `.gitignore`. Если сейчас сделать `git add .`, ключи Voyage/Anthropic уйдут на GitHub;
> 3. `rag_graph/ingest.py` импортирует `pdfplumber` и `nltk`, а в зависимостях их нет.
>
> Поэтому цель новая: поставить проект под git безопасно и на настоящей задаче (недостающие зависимости) пройти цикл **ветка → коммит → PR → merge**.

**Цепочка мыслей:** проект без git = нет истории и бэкапа → `git init` → но сначала решить, что в git **не** должно попасть (`.env`, `.venv`) → `.gitignore` → первый коммит в `main` → новая работа (зависимости для `ingest.py`) идёт в **ветку**, чтобы `main` оставался рабочим → PR → merge.

Команды для **cmd**. Папка: `E:\Repositories\Work Repositories\rag-langgraph`.

> **Минимум (30 мин):** шаги 2–4. Ветку и PR (5–7) можно в следующий раз.

## Шаг 0 · Хвосты (5 мин)

1. `notes/week01/uv.md`: допиши оборванный ответ 5 и посмотри ещё раз на `sys.base_prefix` (почему это Python 3.13 от uv, а не `C:\Python314`?).
2. Anki: `anki/README.md` → прочитать 17 карточек → импорт.

## Шаг 1 · Чтение: ✅ сделано (Pro Git 3.1–3.2)

## Шаг 2 · Разведка (5 мин)

```cmd
cd "E:\Repositories\Work Repositories\rag-langgraph"
git status
dir /a
```

Ожидаемо: `fatal: not a git repository`. **Если вместо этого git показал репозиторий** (значит, git стоит на родительской папке `AI_enginer_from_scratch`), остановись и напиши тутору.

**Вопрос в конспект:** что лежит в `.env` (названия переменных, **не значения**) и чем опасно, если этот файл окажется в публичном репозитории?

## Шаг 3 · .gitignore — до `git init` (10 мин)

Создай файл `.gitignore` в корне проекта. Сам реши, что туда писать. Обязательно должно быть исключено:
- окружение uv;
- файл с ключами;
- кэш Python (`__pycache__/`);
- служебные папки Jupyter (`.ipynb_checkpoints/`).

Подсказка: вспомни `.gitignore`, который сделал `uv init` в `ai-infra-starter`.

Потом создай `.env.example` с теми же названиями переменных, но **без значений** (`VOYAGE_API_KEY=`). Он пойдёт в git, чтобы другой разработчик знал, какие ключи нужны.

## Шаг 4 · Первый коммит в main (10 мин)

```cmd
git init
git branch -M main
git add .
git status
```

**Стоп-проверка перед коммитом:** в списке `Changes to be committed` **не должно быть** `.env` и `.venv`. Проверь так:
```cmd
git check-ignore -v .env .venv
```
Обе строки должны показать правило из `.gitignore`. Если `.env` в списке → `git rm --cached .env`, поправь `.gitignore`, снова `git add .`.

```cmd
git commit -m "chore: init repo"
```

GitHub: создай пустой репозиторий `rag-langgraph` (без README), затем:
```cmd
git remote add origin https://github.com/M4x4T/rag-langgraph.git
git push -u origin main
```
Открой репо на GitHub и глазами убедись, что `.env` там нет.

## Шаг 5 · Ветка под настоящую задачу (15 мин)

`ingest.py` импортирует `pdfplumber` и `nltk`. **Сначала увидь проблему:**
```cmd
uv run python -c "import pdfplumber, nltk"
```
Какую ошибку получил? Почему uv не поставил эти пакеты сам? (Свяжи с тем, где uv берёт список пакетов.)

**Предсказание до запуска:** после `git switch -c chore/ingest-deps` что покажет `git branch` и где будет `*`?

```cmd
git switch -c chore/ingest-deps
git branch
uv add pdfplumber nltk
git diff pyproject.toml
uv run python -c "import pdfplumber, nltk; print('ok')"
```

В `pyproject.toml` есть `pypdf`, но `ingest.py` его не использует. Реши сам: оставить или убрать (`uv remove pypdf`)? Запиши решение и причину в конспект.

```cmd
git add .
git commit -m "chore: add pdfplumber and nltk for ingestion"
```

## Шаг 6 · Увидеть ветки своими глазами (5 мин)

**Предсказание:** если переключиться на `main`, будет ли `pdfplumber` в `pyproject.toml`?
```cmd
git switch main
findstr pdfplumber pyproject.toml
git switch chore/ingest-deps
findstr pdfplumber pyproject.toml
```
Объясни результат через картинку «метки на коммитах» из 3.1.

## Шаг 7 · Pull Request и merge (15 мин)

```cmd
git push -u origin chore/ingest-deps
```
1. GitHub → **Compare & pull request**.
2. Заголовок: `chore: add pdfplumber and nltk for ingestion`. Описание: зачем (ingest.py их импортирует) и как проверить (`uv sync` → `uv run python -c "import pdfplumber, nltk"`).
3. Посмотри **Files changed**.
4. **Merge pull request** → **Delete branch**.
5. Локально:
```cmd
git switch main
git pull
git
git log --oneline --graph
```
Найди в `--graph` коммит слияния. Сколько у него родителей?

## Шаг 8 · Закрыть сессию (5 мин)

- [ ] `LOG.md`: строка со ссылкой на PR
- [ ] `NEXT.md`: первое действие следующей сессии
- [ ] 3–5 карточек по веткам в `anki/week01.tsv` → импорт
- [ ] коммит + push в `ai-eng-journey`
- [ ] тутору: «проверь»

**Готово, когда:** `rag-langgraph` на GitHub без `.env`, PR смёрджен, `uv run python -c "import pdfplumber, nltk"` работает.
