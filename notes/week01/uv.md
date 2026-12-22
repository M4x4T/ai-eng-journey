# Неделя 1 · uv

Отвечай своими словами, коротко. Не можешь ответить — вопрос к тутору.

## Вопросы по чтению

1. Какие три вещи, которые вчера ты делал руками (`venv`, активация, `pip install`), `uv` делает сам?

Автоматически создаёт виртуальное окружение и основные файлы такие как pyproject.toml, uv.lock для слежки зависимостей
и ешё сам  управляет зависимостями например мы установили пакет он сам запишет эти зависимости в файлы выше и если установить новый пакет и например возникнет конфликт то он автоматически решит и ешё запустит скрипт автоматом через виртуальное окружение с помошью uv run 

2. Что хранится в `pyproject.toml`, а что в `uv.lock`? Почему нужны оба файла?

В первом файле будут храниться вся информация про проект версия лицензия авторы и зависимости а во втором файле будут лежать зависимости с точной версией для воспроизвадимости кода 

3. Какой из этих файлов кладут в git: `pyproject.toml`, `uv.lock`, `.venv/`, `.python-version`? Почему?

Папки созданные для виртуального окружения локальны и не будут работать у других так что они бесполезны и вообше весят много они не идут в гит а вот все остальные 3 идут так как содержат информацию об метаданных, точные версии пакетов, 
версия пайтона в далнейшем uv будет использовать эту информацию для синхронизации 

4. Что делает `uv add`, кроме установки пакета?

Изменяет информацию и регестрирует пакеты и версии проекта в определённые  файлы 

5. Чем `uv run` отличается от обычного `python` в терминале? Свяжи с вопросом 5 из `venv.md`.

python вызывает интерпретатор торчащий в PATH  а uv run находит, создаёт и синхронизирует окружение проекта перед запуском кода потому что винтуальное окружение можно использовать без активации её в терминале

6. Что делает `uv sync` и когда он нужен?

uv sync приводит .venv точно к версиям из uv.lock: доставляет недостающее, удаляет лишнее. Нужен после git clone, когда .venv сломан или удалён, и когда uv.lock изменился (новые пакеты).

## Эксперимент

**Файлы после `uv init`:**

```
Directory of E:\Repositories\Work Repositories\ai-infra-starter

19/12/2026  11:12 pm    <DIR>          .
19/12/2026  11:12 pm    <DIR>          ..
19/12/2026  11:12 pm    <DIR>          .git
19/12/2026  11:12 pm               109 .gitignore
19/12/2026  11:12 pm                 5 .python-version
19/12/2026  11:12 pm               386 pyproject.toml
19/12/2026  11:12 pm                 0 README.md
19/12/2026  11:12 pm    <DIR>          src
               4 File(s)            500 bytes
               4 Dir(s)  448,335,720,448 bytes free
```

**Что добавилось после `uv add requests`:**

```
E:\Repositories\Work Repositories\ai-infra-starter>dir /a
 Volume in drive E is Ssd Documents
 Volume Serial Number is 0CBE-A9FE

 Directory of E:\Repositories\Work Repositories\ai-infra-starter

19/12/2026  11:19 pm    <DIR>          .
19/12/2026  11:12 pm    <DIR>          ..
19/12/2026  11:12 pm    <DIR>          .git
19/12/2026  11:12 pm               109 .gitignore
19/12/2026  11:12 pm                 5 .python-version
19/12/2026  11:18 pm    <DIR>          .venv
19/12/2026  11:19 pm               411 pyproject.toml
19/12/2026  11:12 pm                 0 README.md
19/12/2026  11:12 pm    <DIR>          src
19/12/2026  11:19 pm            39,641 uv.lock
               5 File(s)         40,166 bytes
               5 Dir(s)  448,333,004,800 bytes free

```

**`python check_env.py` против `uv run check_env.py`:**

```
E:\Repositories\Work Repositories\ai-infra-starter>python check_env.py
Интерпретатор (sys.executable): C:\Python314\python.exe
sys.prefix:                     C:\Python314
sys.base_prefix:                C:\Python314
Внутри venv?                    НЕТ
Куда ставятся пакеты (purelib): C:\Python314\Lib\site-packages
Пути site-packages:
  - C:\Python314
  - C:\Python314\Lib\site-packages

E:\Repositories\Work Repositories\ai-infra-starter>uv run check_env.py
Интерпретатор (sys.executable): E:\Repositories\Work Repositories\ai-infra-starter\.venv\Scripts\python.exe
sys.prefix:                     E:\Repositories\Work Repositories\ai-infra-starter\.venv
sys.base_prefix:                C:\Users\maksat\AppData\Roaming\uv\python\cpython-3.13-windows-x86_64-none
Внутри venv?                    ДА
Куда ставятся пакеты (purelib): E:\Repositories\Work Repositories\ai-infra-starter\.venv\Lib\site-packages
Пути site-packages:
  - E:\Repositories\Work Repositories\ai-infra-starter\.venv
  - E:\Repositories\Work Repositories\ai-infra-starter\.venv\Lib\site-packages

```

**Что изменилось и почему:**
uv run автоматически запустил код через виртуальное окружение и ссылается на виртуальный интерпретатор поэтому при втором запуске установка пакета сохранилась внутри venv 

## Мой вывод в одном предложении

uv Удобный швецарский нож для проекта: установка пакетов, менеджер управления зависимостями и версиями.