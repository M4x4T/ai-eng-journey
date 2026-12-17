"""Показывает, какой Python сейчас работает и находится ли он в виртуальном окружении.

Запусти этот скрипт дважды: снаружи venv и внутри — и сравни вывод.
"""
import sys
import site
import sysconfig

in_venv = sys.prefix != sys.base_prefix

print(f"Интерпретатор (sys.executable): {sys.executable}")
print(f"sys.prefix:                     {sys.prefix}")
print(f"sys.base_prefix:                {sys.base_prefix}")
print(f"Внутри venv?                    {'ДА' if in_venv else 'НЕТ'}")
print(f"Куда ставятся пакеты (purelib): {sysconfig.get_paths()['purelib']}")
print("Пути site-packages:")
for p in site.getsitepackages():
    print(f"  - {p}")
