# Ловушки (Traps) — Rogue 5.4.4

| # | Константа | tr_name | Эффект |
|---|---|---|---|
| 0 | `T_DOOR` | a trapdoor | Падение на следующий уровень (level++, new_level()); «you fell into a trap!» |
| 1 | `T_ARROW` | an arrow trap | Стрела: swing(s_lvl-1, s_arm, 1); при попадании roll(1,6) урона; иначе стрела падает на пол: «an arrow shoots past you» |
| 2 | `T_SLEEP` | a sleeping gas trap | Сон: no_command += SLEEPTIME; «a strange white mist envelops you and you fall asleep» |
| 3 | `T_BEAR` | a beartrap | Обездвиживает на BEARTIME ходов: «you are caught in a bear trap» |
| 4 | `T_TELEP` | a teleport trap | Телепортирует на случайное место уровня (teleport()) |
| 5 | `T_DART` | a poison dart trap | Дротик: swing(s_lvl+1, s_arm, 1); при попадании roll(1,4) урона + Str-1 (если нет R_SUSTSTR и не save(VS_POISON)); «a small dart just hit you in the shoulder» |
| 6 | `T_RUST` | a rust trap | Ржавчина: rust_armor(cur_armor); «a gush of water hits you on the head» |
| 7 | `T_MYST` | a mysterious trap | Случайный эффект rnd(11) — от «parallel dimension» до «you pack turns <color>!» |

## Обозначения

- **#** — индекс в массиве `tr_name[]` и константа `T_*` (см. `rogue.h`).
- **tr_name** — английское название ловушки (5.4.4).
- **Эффект** — по коду `switch (tr)` в `be_trapped()` (`move.c`); в кавычках — оригинальные сообщения.

## Примечания

- `NTRAPS = 8`, `MAXTRAPS = 10`, `TRAP = '^'` (символ ловушки на карте).
- В 5.4.5j добавлены не влияющие на перевод изменения: проверка `JROGUE_MAX_DUNGEON_LEVEL`
  для `T_DOOR`, `jrogue_add_turns` (защита от переполнения) для `T_BEAR`/`T_SLEEP`,
  `jec_draw_terrain_at` для `T_TELEP`, NULL-проверка для `arrow`.
- Английские строки в 5.4.5j обёрнуты в `JSTR("...", "english")` и совпадают с 5.4.4 дословно.
