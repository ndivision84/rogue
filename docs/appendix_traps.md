# Приложение H. Ловушки (Traps) — Rogue 5.4.4

> Источник данных: `docs/data/traps.md` (8 записей; сверка 5.4.4 ↔ 5.4.5j — 8/8).
> Формат имён: русское название (English original).
> Лицензия перевода: CC BY-NC-SA 4.0 (© Nordic Division).

| # | Константа | Название | Эффект |
|---|---|---|---|
| 0 | `T_DOOR` | люк (a trapdoor) | Падение на следующий уровень (level++, new_level()); «you fell into a trap!» |
| 1 | `T_ARROW` | ловушка со стрелой (an arrow trap) | Стрела: swing(s_lvl-1, s_arm, 1); при попадании roll(1,6) урона; иначе стрела падает на пол: «an arrow shoots past you» |
| 2 | `T_SLEEP` | ловушка с усыпляющим газом (a sleeping gas trap) | Сон: no_command += SLEEPTIME; «a strange white mist envelops you and you fall asleep» |
| 3 | `T_BEAR` | медвежий капкан (a beartrap) | Обездвиживает на BEARTIME ходов: «you are caught in a bear trap» |
| 4 | `T_TELEP` | ловушка телепортации (a teleport trap) | Телепортирует на случайное место уровня (teleport()) |
| 5 | `T_DART` | ловушка с отравленным дротиком (a poison dart trap) | Дротик: swing(s_lvl+1, s_arm, 1); при попадании roll(1,4) урона + Str-1 (если нет R_SUSTSTR и не save(VS_POISON)); «a small dart just hit you in the shoulder» |
| 6 | `T_RUST` | ловушка ржавчины (a rust trap) | Ржавчина: rust_armor(cur_armor); «a gush of water hits you on the head» |
| 7 | `T_MYST` | таинственная ловушка (a mysterious trap) | Случайный эффект rnd(11) — от «parallel dimension» до «you pack turns <color>!» |

## Обозначения

- **#** — индекс в массиве `tr_name[]` и константа `T_*` (см. `rogue.h`).
- **Название** — русское (English original из `tr_name[]`).
- **Эффект** — по `switch (tr)` в `be_trapped()` (`move.c`); в кавычках — оригинальные сообщения.

## Примечания

- `NTRAPS = 8`, `MAXTRAPS = 10`, `TRAP = '^'` (символ ловушки на карте).
- Оригинальная опечатка в `move.c` (5.4.4): `you pack turns <color>!` (вместо `your pack`) — сохранена как есть.
- В 5.4.5j добавлены не влияющие на перевод изменения: проверка `JROGUE_MAX_DUNGEON_LEVEL` для `T_DOOR`, `jrogue_add_turns` для `T_BEAR`/`T_SLEEP`, `jec_draw_terrain_at` для `T_TELEP`, NULL-проверка для `arrow`.
