# Опции (Options) — Rogue 5.4.4

| Опция | Тип | По умолчанию | Prompt |
|---|---|---|---|
| terse | bool | noterse | Terse output |
| flush | bool | noflush | Flush typeahead during battle |
| jump | bool | nojump | Show position only at end of run |
| seefloor | bool (special) | seefloor | Show the lamp-illuminated floor |
| passgo | bool | nopassgo | Follow turnings in passageways |
| tombstone | bool | tombstone | Print out tombstone when killed |
| inven | inventory style | overwrite | Inventory style |
| name | string | account name | Name |
| fruit | string | slime-mold | Fruit |
| file | string | ~/rogue.save | Save file |

## Обозначения

- **Тип** — по имени `get-функции` в `optlist[]`: `bool` (get_bool/get_sf),
  `string` (get_str), `inventory style` (get_inv_t).
- **По умолчанию** — из `extern.c` (5.4.4) и оригинального руководства.
- **Prompt** — приглашение из `optlist[]`.

## Опции, добавленные в 5.4.5j

| Опция | Тип | По умолчанию | Prompt |
|---|---|---|---|
| color | bool | color | Use color mode |
| cursor | bool | nocursor | Show cursor during play |
| language | language | auto | Language |

Эти опции **отсутствуют в 5.4.4** и добавлены в 5.4.5j (leopard-gecko/rogue_5.4.5_jec):
- `color` — цветной режим (jec-рендер).
- `cursor` — показывать курсор во время игры.
- `language` — язык интерфейса (`en`/`ja`/`auto`).

## Примечания

- `inven` в `extern.c` (5.4.4) инициализирован как `INV_OVER` (`0`),
  но в `main.c` (строка ~267) переопределяется на `INV_CLEAR` при поддержке терминала —
  поэтому оригинальное руководство указывает `[overwrite]`.
- `file` в 5.4.4 по умолчанию `~/rogue.save`; в 5.4.5j — `rogue.save` (без `~/`).
- `name`, `fruit`, `file` — строковые опции; в `optlist[]` их переменные (`whoami`, `fruit`, `file_name`)
  передаются **без `&`** (это массивы `char[]`, а не `char*`), что отражено в скрипте.
