# Команды (Commands) — Rogue 5.4.4

| Клавиша | Описание | Доступна с начала? |
|---|---|---|
| `?` | prints help | Да |
| `/` | identify object | Да |
| `h` | left | Да |
| `j` | down | Да |
| `k` | up | Да |
| `l` | right | Да |
| `y` | up & left | Да |
| `u` | up & right | Да |
| `b` | down & left | Да |
| `n` | down & right | Да |
| `H` | run left | Нет |
| `J` | run down | Нет |
| `K` | run up | Нет |
| `L` | run right | Нет |
| `Y` | run up & left | Нет |
| `U` | run up & right | Нет |
| `B` | run down & left | Нет |
| `N` | run down & right | Нет |
| `^H` | run left until adjacent | Нет |
| `^J` | run down until adjacent | Нет |
| `^K` | run up until adjacent | Нет |
| `^L` | run right until adjacent | Нет |
| `^Y` | run up & left until adjacent | Нет |
| `^U` | run up & right until adjacent | Нет |
| `^B` | run down & left until adjacent | Нет |
| `^N` | run down & right until adjacent | Нет |
| `NUL` | <SHIFT><dir>: run that way | Да |
| `NUL` | <CTRL><dir>: run till adjacent | Да |
| `f` | <dir>	fight till death or near death | Да |
| `t` | <dir>	throw something | Да |
| `m` | <dir>	move onto without picking up | Да |
| `z` | <dir>	zap a wand in a direction | Да |
| `^` | <dir>	identify trap type | Да |
| `s` | search for trap/secret door | Да |
| `>` | go down a staircase | Да |
| `<` | go up a staircase | Да |
| `.` | rest for a turn | Да |
| `,` | pick something up | Да |
| `i` | inventory | Да |
| `I` | inventory single item | Да |
| `q` | quaff potion | Да |
| `r` | read scroll | Да |
| `e` | eat food | Да |
| `w` | wield a weapon | Да |
| `W` | wear armor | Да |
| `T` | take armor off | Да |
| `P` | put on ring | Да |
| `R` | remove ring | Да |
| `d` | drop object | Да |
| `c` | call object | Да |
| `a` | repeat last command | Да |
| `)` | print current weapon | Да |
| `]` | print current armor | Да |
| `=` | print current rings | Да |
| `@` | print current stats | Да |
| `D` | recall what's been discovered | Да |
| `o` | examine/set options | Да |
| `^R` | redraw screen | Да |
| `^P` | repeat last message | Да |
| `ESC` | cancel command | Да |
| `S` | save game | Да |
| `Q` | quit | Да |
| `!` | shell escape | Да |
| `F` | <dir>	fight till either of you dies | Да |
| `v` | print version number | Да |

## Обозначения

- **Клавиша** — нормализованное имя: `^H` = Ctrl-H, `ESC` = Escape, `NUL` = специальные строки-легенды.
- **Описание** — из `helpstr[]` (5.4.4), с обрезанным ведущим табом.
- **Доступна с начала?** — поле `h_help` (`TRUE` — команда доступна сразу;
  `FALSE` — только после «открытия» (в 5.4.4 — run-команды).

## Специальные строки (NUL)

- Две записи с ключом `\0` — это не команды, а строки-легенды:
  `<SHIFT><dir>: run that way` и `<CTRL><dir>: run till adjacent`.

## Обозначения направлений

- `<dir>` в описании — направление (например, `h`, `j`, `k`, `l`, `y`, `u`, `b`, `n`).
- `f` — «fight till death or near death» (сражаться, пока не умрёшь или почти не умрёшь).
- `F` — «fight till either of you dies» (сражаться, пока один из вас не умрёт).
