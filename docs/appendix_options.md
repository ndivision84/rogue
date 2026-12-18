# Приложение I. Опции (Options) — Rogue 5.4.4

> Источник данных: `docs/data/options.md` (10 опций в 5.4.4 + 3 новые в 5.4.5j).
> Формат имён: русское название (English original).
> Лицензия перевода: CC BY-NC-SA 4.0 (© Nordic Division).

## Опции 5.4.4

| Опция | Тип | По умолчанию | Prompt |
|---|---|---|---|
| `terse` | bool | noterse | Краткий вывод (Terse output) |
| `flush` | bool | noflush | Сброс упреждающего ввода в бою (Flush typeahead during battle) |
| `jump` | bool | nojump | Показывать позицию только в конце бега (Show position only at end of run) |
| `seefloor` | bool (special) | seefloor | Показывать освещённый пол (Show the lamp-illuminated floor) |
| `passgo` | bool | nopassgo | Следовать поворотам в проходах (Follow turnings in passageways) |
| `tombstone` | bool | tombstone | Выводить надгробие при смерти (Print out tombstone when killed) |
| `inven` | inventory style | overwrite | Стиль инвентаря (Inventory style) |
| `name` | string | account name | Имя (Name) |
| `fruit` | string | slime-mold | Фрукт (Fruit) |
| `file` | string | ~/rogue.save | Файл сохранения (Save file) |

## Опции, добавленные в 5.4.5j

| Опция | Тип | По умолчанию | Prompt |
|---|---|---|---|
| `color` | bool | color | Цветной режим (Use color mode) |
| `cursor` | bool | nocursor | Показывать курсор во время игры (Show cursor during play) |
| `language` | language | auto | Язык интерфейса (Language) |

## Обозначения

- **Тип** — по имени `get-функции` в `optlist[]`: `bool` (get_bool/get_sf), `string` (get_str), `inventory style` (get_inv_t), `language` (get_lang).
- **По умолчанию** — из `extern.c` (5.4.4) и оригинального руководства.
- **Prompt** — приглашение из `optlist[]` (русский перевод + English original).

## Примечания

- `inven` в `extern.c` (5.4.4) инициализирован как `INV_OVER` (`0`), но в `main.c` переопределяется на `INV_CLEAR` при поддержке терминала.
- `file` в 5.4.4 по умолчанию `~/rogue.save`; в 5.4.5j — `rogue.save`.
- `name`, `fruit`, `file` — строковые опции; переменные (`whoami`, `fruit`, `file_name`) — массивы `char[]` (без `&`).
- Опции `color`, `cursor`, `language` в 5.4.4 отсутствуют (добавлены в 5.4.5j).
