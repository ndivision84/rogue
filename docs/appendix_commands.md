# Приложение J. Команды (Commands) — Rogue 5.4.4

> Источник данных: `docs/data/commands.md` (65 записей; сверка 5.4.4 ↔ 5.4.5j — 65/65).
> Формат: клавиша (inline-code) — русское описание (English original).
> Лицензия перевода: CC BY-NC-SA 4.0 (© Nordic Division).

| Клавиша | Описание | С начала? |
|---|---|---|
| `?` | справка (prints help) | Да |
| `/` | опознать объект (identify object) | Да |
| `h` | влево (left) | Да |
| `j` | вниз (down) | Да |
| `k` | вверх (up) | Да |
| `l` | вправо (right) | Да |
| `y` | вверх-влево (up & left) | Да |
| `u` | вверх-вправо (up & right) | Да |
| `b` | вниз-влево (down & left) | Да |
| `n` | вниз-вправо (down & right) | Да |
| `H` | бег влево (run left) | Нет |
| `J` | бег вниз (run down) | Нет |
| `K` | бег вверх (run up) | Нет |
| `L` | бег вправо (run right) | Нет |
| `Y` | бег вверх-влево (run up & left) | Нет |
| `U` | бег вверх-вправо (run up & right) | Нет |
| `B` | бег вниз-влево (run down & left) | Нет |
| `N` | бег вниз-вправо (run down & right) | Нет |
| `^H` | бег влево до соседней клетки (run left until adjacent) | Нет |
| `^J` | бег вниз до соседней клетки (run down until adjacent) | Нет |
| `^K` | бег вверх до соседней клетки (run up until adjacent) | Нет |
| `^L` | бег вправо до соседней клетки (run right until adjacent) | Нет |
| `^Y` | бег вверх-влево до соседней клетки (run up & left until adjacent) | Нет |
| `^U` | бег вверх-вправо до соседней клетки (run up & right until adjacent) | Нет |
| `^B` | бег вниз-влево до соседней клетки (run down & left until adjacent) | Нет |
| `^N` | бег вниз-вправо до соседней клетки (run down & right until adjacent) | Нет |
| `NUL` | `<SHIFT><dir>: run that way` | Да |
| `NUL` | `<CTRL><dir>: run till adjacent` | Да |
| `f` | сражаться до смерти или почти до неё (`<dir> fight till death or near death`) | Да |
| `t` | бросить предмет (`<dir> throw something`) | Да |
| `m` | переместиться, не поднимая (`<dir> move onto without picking up`) | Да |
| `z` | выстрелить жезлом (`<dir> zap a wand in a direction`) | Да |
| `^` | определить тип ловушки (`<dir> identify trap type`) | Да |
| `s` | поиск ловушек и секретных дверей (search for trap/secret door) | Да |
| `>` | спуститься по лестнице (go down a staircase) | Да |
| `<` | подняться по лестнице (go up a staircase) | Да |
| `.` | отдохнуть ход (rest for a turn) | Да |
| `,` | поднять предмет (pick something up) | Да |
| `i` | инвентарь (inventory) | Да |
| `I` | инвентарь одного предмета (inventory single item) | Да |
| `q` | выпить зелье (quaff potion) | Да |
| `r` | прочитать свиток (read scroll) | Да |
| `e` | съесть еду (eat food) | Да |
| `w` | взять оружие в руки (wield a weapon) | Да |
| `W` | надеть броню (wear armor) | Да |
| `T` | снять броню (take armor off) | Да |
| `P` | надеть кольцо (put on ring) | Да |
| `R` | снять кольцо (remove ring) | Да |
| `d` | бросить предмет (drop object) | Да |
| `c` | назвать предмет (call object) | Да |
| `a` | повторить последнюю команду (repeat last command) | Да |
| `)` | показать текущее оружие (print current weapon) | Да |
| `]` | показать текущую броню (print current armor) | Да |
| `=` | показать текущие кольца (print current rings) | Да |
| `@` | показать текущий статус (print current stats) | Да |
| `D` | что было обнаружено (recall what's been discovered) | Да |
| `o` | опции: просмотр и установка (examine/set options) | Да |
| `^R` | перерисовать экран (redraw screen) | Да |
| `^P` | повторить последнее сообщение (repeat last message) | Да |
| `ESC` | отменить команду (cancel command) | Да |
| `S` | сохранить игру (save game) | Да |
| `Q` | выйти (quit) | Да |
| `!` | выйти в оболочку (shell escape) | Да |
| `F` | сражаться, пока один из вас не умрёт (`<dir> fight till either of you dies`) | Да |
| `v` | номер версии (print version number) | Да |

## Обозначения

- **С начала?** — поле `h_help` (`TRUE` — команда доступна сразу; `FALSE` — run-команды открываются позже).
- `^X` — управляющий символ (Ctrl-X); `ESC` — Escape; `NUL` — специальные строки-легенды (`\0`).
- `<dir>` — направление (`h`, `j`, `k`, `l`, `y`, `u`, `b`, `n`).
- **Описания** — из `helpstr[]` (5.4.4); в скобках — English original.
- **Примечание:** в 5.4.5j английские описания совпадают с 5.4.4 дословно.
