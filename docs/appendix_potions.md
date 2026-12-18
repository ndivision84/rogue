# Приложение D. Зелья (Potions) — Rogue 5.4.4

> Источник данных: `docs/data/potions.md` (14 записей; сверка 5.4.4 ↔ 5.4.5j — 14/14).
> Формат имён: русское название (English original).
> Лицензия перевода: CC BY-NC-SA 4.0 (© Nordic Division).

| Имя | Prob | Worth | Флаги | Длит. | Эффект |
|---|---|---|---|---|---|
| спутанность (confusion) | 7 | 5 | ISHUH | HUHDURATION | Спутанность: «what a tripy feeling!» / «wait, what's going on here…» |
| галлюцинация (hallucination) | 8 | 5 | ISHALU | SEEDURATION | Галлюцинации: «Oh, wow! Everything seems so cosmic!» |
| яд (poison) | 8 | 5 | — | — | Снижает силу (Str) на 1–3; «you feel very sick now» |
| прибавление силы (gain strength) | 13 | 150 | — | — | Повышает силу на 1; «you feel stronger… bulging muscles!» |
| видеть невидимое (see invisible) | 3 | 100 | CANSEE | SEEDURATION | Видит невидимых (CANSEE); «this potion tastes like <fruit> juice» |
| лечение (healing) | 13 | 130 | — | — | Восстанавливает HP: +roll(lvl, 4); «you begin to feel better» |
| обнаружение монстров (monster detection) | 6 | 130 | — | — | Показывает монстров на карте на HUHDURATION ходов |
| обнаружение магии (magic detection) | 6 | 105 | — | — | Показывает магические предметы на уровне (MAGIC) |
| повышение уровня (raise level) | 2 | 250 | — | — | Повышает уровень опыта (raise_level); «you suddenly feel much more skillful» |
| усиленное лечение (extra healing) | 5 | 200 | — | — | Восстанавливает HP: +roll(lvl, 8); может поднять max_hp; «you begin to feel much better» |
| ускорение (haste self) | 5 | 190 | — | — | Ускоряет (add_haste); «you feel yourself moving much faster» |
| восстановление силы (restore strength) | 13 | 130 | — | — | Восстанавливает силу до максимума; «it makes you feel warm all over» |
| слепота (blindness) | 5 | 5 | ISBLIND | SEEDURATION | Ослепляет (ISBLIND); «a cloak of darkness falls around you» |
| левитация (levitation) | 6 | 75 | ISLEVIT | HEALTIME | Левитация (ISLEVIT); «you start to float in the air» |

## Обозначения

- **Prob** — вес при генерации предмета.
- **Worth** — стоимость в золоте.
- **Флаги** — статус-флаг (`ISHUH`, `ISHALU`, `CANSEE`, `ISBLIND`, `ISLEVIT`); `—` — эффект мгновенный.
- **Длит.** — длительность эффекта (`HUHDURATION`, `SEEDURATION`, `HEALTIME`); `—` — эффект мгновенный.
- **Эффект** — по `switch (obj->o_which)` в `potions.c`; в кавычках — оригинальные сообщения игры.
