# Неделя 1 · Docker: установка

Отвечай своими словами, коротко. Не можешь ответить — вопрос к тутору.

## Вопросы

1. Какую проблему решает Docker, которую не решает venv/uv?

venv/uv это виртуальное окружение специфически для Пайтон а Докер это контейнер в котором можно запускать программы базу данных которые имеют каждый собственные зависимости это всё упаковывается в один контейнерр который можно запускать на сервере.

2. Чем образ (image) отличается от контейнера? Аналогия с `uv.lock` и `.venv`.

Образ это набор програм пакетов и зависимостей с конкретными версиями которые работают вместе вкратце шаблон\инструкция для запуска контейнера а контейнер это запушенная среда в котором одновременно работают все необходимые компоненты программы. Аналогия uv.lock это файл в котором записанны все необходимые пакеты и зависимости и их версии а .venv это окружение в котором все эти зависимости устанавливаются и в дальнейшем служат для запуска программы.

3. Зачем Docker на Windows нужен WSL2? (подсказка: контейнеры используют ядро какой ОС?)

Контейнеры используют ядро Линукс поэтому виндовс необходимо установить WSL2.

4. Что сделал `docker run hello-world`, если образа не было локально?

Он скачал образ потому что естли образа нету локально то он автоматически скачает его через докер хаб

5. Что значит `-p 6333:6333`? Какое число — порт на твоём компьютере, а какое — внутри контейнера?

этот флаг означает объединить порт контейнера с хостом так как после запуска контейнер живёт в отдельной сети и чтобы можно было открыть локално мы делаем binding.
У меня стоит один и тоже порт и локально и внутри контейнера 6333 первое число хост второй контейнер.

6. Чем `docker stop` отличается от `docker rm`?

docker stop останавливает контейнер а docker rm удаляет образ     

## Эксперимент

**Вывод `docker images` и `docker ps -a` после hello-world:**

```
E:\Repositories\Work Repositories\ai-eng-journey>docker ps -a
CONTAINER ID   IMAGE                             COMMAND                  CREATED          STATUS                       PORTS                              NAMES
f4a48e39185a   hello-world                       "/hello"                 15 seconds ago   Exited (0) 14 seconds ago                                       optimistic_volhard
0d7ef3b7187b   qdrant/qdrant                     "./entrypoint.sh"        2 minutes ago    Exited (143) 2 minutes ago                                      qdrant
c8401a580013   qdrant/qdrant                     "./entrypoint.sh"        3 minutes ago    Exited (130) 3 minutes ago                                      goofy_mirzakhani
8115a5c14e4f   hello-world                       "/hello"                 24 minutes ago   Exited (0) 24 minutes ago                                       admiring_colden
783ecc8e4b30   docker/welcome-to-docker:latest   "/docker-entrypoint.…"   2 hours ago      Exited (0) 2 hours ago                                          my-first-contaner
80b16da3655d   qdrant/qdrant:latest              "./entrypoint.sh"        4 months ago     Exited (255) 2 hours ago     0.0.0.0:6333-6334->6333-6334/tcp   llama_index_rag-qdrant-1

```

```
E:\Repositories\Work Repositories\ai-eng-journey>docker images
                                                                                                                                                                            i Info →   U  In Use
IMAGE                             ID             DISK USAGE   CONTENT SIZE   EXTRA
docker/welcome-to-docker:latest   c4d56c24da4f       22.2MB         6.03MB    U 
hello-world:latest                8c1bdbe92e92       25.9kB         9.49kB    U 
qdrant/qdrant:latest              0bd98fa7977f        270MB           75MB    U 
sundowndev/phoneinfoga:latest     b9c0eceea404       59.5MB         15.9MB

```

**Qdrant dashboard открылся? Что видно на странице:**

Дашборд и приветственная страница


**Какой компонент rag-langgraph живёт в Docker, а какой в `.venv`:**

база данных для rag стоит в докере остальные компоненты стоят в виртуальном окружении


## Мой вывод в одном предложении

Доккер это контейнер который изолирует и создаёт пространство для запуска приложений и тем самым облегчает работу разработчиков.

