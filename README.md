# Практическое занятие №6. Стандарты кода и линтинг

## Цель работы

Освоить проверку качества и единообразного оформления Python-кода с помощью
Flake8 и Black, а также настроить инструменты в Visual Studio Code.

## Теория

**Линтинг** — статическая проверка исходного кода на ошибки, подозрительные
конструкции и нарушения соглашений о стиле. Flake8 объединяет проверки
PyFlakes, pycodestyle и McCabe.

**Форматирование** — автоматическое приведение исходного кода к единому виду.
Black форматирует Python-код по согласованным правилам и уменьшает количество
споров о стиле оформления.

## Установка

Рекомендуется создать виртуальное окружение:

```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
```

Если PowerShell запрещает запуск скрипта активации, можно вызвать pip через
интерпретатор окружения напрямую:

```powershell
.venv\\Scripts\\python.exe -m pip install -r requirements.txt
```

## Проверка Flake8

Проверить весь проект:

```powershell
python -m flake8 .
```

Проверить только исходный код:

```powershell
python -m flake8 src tests main.py
```

Конфигурация находится в `.flake8`. Максимальная длина строки — 88 символов,
как в настройках Black.

## Форматирование Black

Проверить, какие файлы требуют форматирования, не изменяя их:

```powershell
python -m black --check .
```

Автоматически отформатировать проект:

```powershell
python -m black .
```

Настройки Black находятся в `pyproject.toml`.

## Интеграция с Visual Studio Code

В каталоге `.vscode` добавлены:

- `settings.json` — запуск pytest, форматирование при сохранении и выбор Black;
- `extensions.json` — список рекомендуемых расширений Python, Black Formatter
  и Flake8.

Открой проект в VS Code и установи рекомендуемые расширения из уведомления
Workspace Recommendations. Для ручной установки открой Extensions (`Ctrl+Shift+X`)
и найди Python, Black Formatter и Flake8 от Microsoft.

После установки пакетов открой Python-файл и сохрани его (`Ctrl+S`): Black
автоматически приведёт форматирование к единому стилю. Flake8 будет показывать
замечания в редакторе.

## Комплексная проверка

```powershell
python -m flake8 src tests main.py
python -m black --check .
python -m pytest -v
```

## Результат

В проект добавлены конфигурации Flake8 и Black, зависимости, настройки VS Code.
Python-файлы приведены к единому стилю оформления. После установки зависимостей
команды выше позволяют проверить линтинг, форматирование и ранее созданные тесты.
