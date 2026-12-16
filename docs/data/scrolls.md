# Свитки (Scrolls) — Rogue 5.4.4

| Имя | Prob | Worth | Эффект |
|---|---|---|---|
| monster confusion | 7 | 140 | Руки светятся: «your hands begin to glow <red>»; монстры могут путаться |
| magic mapping | 4 | 150 | Карта уровня: «oh, now this scroll has a map on it» |
| hold monster | 2 | 180 | Замораживает монстров в радиусе 2 клеток: «the monster(s) freeze» |
| sleep | 3 | 5 | Заснуть на rnd(SLEEPTIME)+4 ходов: «you fall asleep» |
| enchant armor | 7 | 160 | Снижает AC брони на 1, снимает проклятие; «your armor glows <silver>» |
| identify potion | 10 | 80 | Опознаёт одно зелье: «this scroll is an <name> scroll» |
| identify scroll | 10 | 80 | Опознаёт один свиток: «this scroll is an <name> scroll» |
| identify weapon | 6 | 80 | Опознаёт одно оружие: «this scroll is an <name> scroll» |
| identify armor | 7 | 100 | Опознаёт одну броню: «this scroll is an <name> scroll» |
| identify ring, wand or staff | 10 | 115 | Опознаёт кольцо/жезл/посох: «this scroll is an <name> scroll» |
| scare monster | 3 | 200 | Пугает монстров (эффект временный): «you hear maniacal laughter in the distance» |
| food detection | 2 | 60 | Показывает еду на карте: «Your nose tingles and you smell food.» |
| teleportation | 5 | 165 | Телепортирует на случайное место уровня (если сменилась комната — узнаётся) |
| enchant weapon | 8 | 150 | Улучшает оружие: +1 к o_hplus или o_dplus; «your <weapon> glows <blue>» |
| create monster | 4 | 75 | Создаёт монстра рядом: «you hear a faint cry of anguish in the distance» (если некуда) |
| remove curse | 7 | 105 | Снимает проклятия со всей экипировки: «you feel in touch with the Universal Onenes» |
| aggravate monsters | 3 | 20 | Злит всех монстров уровня: «you hear a high pitched humming noise» |
| protect armor | 2 | 250 | Защищает броню (ISPROT): «your armor is covered by a shimmering <gold> shield» |

## Обозначения

- **Prob** — вес при генерации предмета.
- **Worth** — стоимость в золоте.
- **Эффект** — по коду `switch (obj->o_which)` в `scrolls.c`; в кавычках — оригинальные сообщения игры.
