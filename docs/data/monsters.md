# Монстры (Monsters) — Rogue 5.4.4

| Буква | Имя | Carry | Флаги | Exp | Lvl | Arm | HP | Урон |
|---|---|---|---|---|---|---|---|---|
| A | aquator | 0 | ISMEAN | 20 | 5 | 2 | ___ | 0x0/0x0 |
| B | bat | 0 | ISFLY | 1 | 1 | 3 | ___ | 1x2 |
| C | centaur | 15 | — | 17 | 4 | 4 | ___ | 1x2/1x5/1x5 |
| D | dragon | 100 | ISMEAN | 5000 | 10 | -1 | ___ | 1x8/1x8/3x10 |
| E | emu | 0 | ISMEAN | 2 | 1 | 7 | ___ | 1x2 |
| F | venus flytrap | 0 | ISMEAN | 80 | 8 | 3 | ___ | %%%x0 |
| G | griffin | 20 | ISMEAN, ISFLY, ISREGEN | 2000 | 13 | 2 | ___ | 4x3/3x5 |
| H | hobgoblin | 0 | ISMEAN | 3 | 1 | 5 | ___ | 1x8 |
| I | ice monster | 0 | — | 5 | 1 | 9 | ___ | 0x0 |
| J | jabberwock | 70 | — | 3000 | 15 | 6 | ___ | 2x12/2x4 |
| K | kestrel | 0 | ISMEAN, ISFLY | 1 | 1 | 7 | ___ | 1x4 |
| L | leprechaun | 0 | — | 10 | 3 | 8 | ___ | 1x1 |
| M | medusa | 40 | ISMEAN | 200 | 8 | 2 | ___ | 3x4/3x4/2x5 |
| N | nymph | 100 | — | 37 | 3 | 9 | ___ | 0x0 |
| O | orc | 15 | ISGREED | 5 | 1 | 6 | ___ | 1x8 |
| P | phantom | 0 | ISINVIS | 120 | 8 | 3 | ___ | 4x4 |
| Q | quagga | 0 | ISMEAN | 15 | 3 | 3 | ___ | 1x5/1x5 |
| R | rattlesnake | 0 | ISMEAN | 9 | 2 | 3 | ___ | 1x6 |
| S | snake | 0 | ISMEAN | 2 | 1 | 5 | ___ | 1x3 |
| T | troll | 50 | ISREGEN, ISMEAN | 120 | 6 | 4 | ___ | 1x8/1x8/2x6 |
| U | black unicorn | 0 | ISMEAN | 190 | 7 | -2 | ___ | 1x9/1x9/2x9 |
| V | vampire | 20 | ISREGEN, ISMEAN | 350 | 8 | 1 | ___ | 1x10 |
| W | wraith | 0 | — | 55 | 5 | 4 | ___ | 1x6 |
| X | xeroc | 30 | — | 100 | 7 | 7 | ___ | 4x4 |
| Y | yeti | 30 | — | 50 | 4 | 6 | ___ | 1x6/1x6 |
| Z | zombie | 0 | ISMEAN | 6 | 2 | 8 | ___ | 1x8 |

## Обозначения

- `XX` — сила (Str) задаётся при генерации уровня.
- `___` — здоровье (HP) задаётся при генерации уровня.
- `0x0` — урон: «число кубиков × грань»; `0x0/0x0` — несколько атак.
- `ISMEAN` — агрессивный (атакует первым).
- `ISFLY` — летает.
- `ISREGEN` — регенерирует здоровье.
- `ISGREED` — жадный (стремится к золоту).
- `ISINVIS` — невидим.
- `—` — флагов нет.

## Примечание

- `venus flytrap`: урон `%%%x0` — специальное значение, задаётся программно при генерации (см. комментарий в `extern.c`).
