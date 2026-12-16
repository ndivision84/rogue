#!/usr/bin/env python3
"""
extract_scrolls.py — Таблица свитков Rogue 5.4.4 из extern.c (scr_info[]) +
эффекты из scrolls.c (switch в read_scroll()), с перекрёстной проверкой по 5.4.5j.

Использование:
    python3 extract_scrolls.py <extern.c 544> <extern.c 545j> <выход.md>
"""
import re
import sys
from pathlib import Path

RE_SCR_544 = re.compile(
    r'^\{\s*"([^"]+)",\s*(\d+),\s*(\d+),\s*NULL,\s*(?:TRUE|FALSE)\s*\},?.*$'
)
RE_SCR_545J = re.compile(
    r'^\{\s*JSTR_STATIC\("([^"]+)",\s*"([^"]+)"\),\s*(\d+),\s*(\d+),\s*NULL,\s*(?:TRUE|FALSE)\s*\},?.*$'
)

# Эффекты свитков — вручную выверены по switch (obj->o_which) в scrolls.c.
# Ключ — имя из scr_info[] (английское, как в 5.4.4).
# В кавычках — оригинальные сообщения игры (msg).
EFFECTS = {
    "monster confusion":           "Руки светятся: «your hands begin to glow <red>»; монстры могут путаться",
    "magic mapping":               "Карта уровня: «oh, now this scroll has a map on it»",
    "hold monster":                "Замораживает монстров в радиусе 2 клеток: «the monster(s) freeze»",
    "sleep":                       "Заснуть на rnd(SLEEPTIME)+4 ходов: «you fall asleep»",
    "enchant armor":               "Снижает AC брони на 1, снимает проклятие; «your armor glows <silver>»",
    "identify potion":             "Опознаёт одно зелье: «this scroll is an <name> scroll»",
    "identify scroll":             "Опознаёт один свиток: «this scroll is an <name> scroll»",
    "identify weapon":             "Опознаёт одно оружие: «this scroll is an <name> scroll»",
    "identify armor":              "Опознаёт одну броню: «this scroll is an <name> scroll»",
    "identify ring, wand or staff": "Опознаёт кольцо/жезл/посох: «this scroll is an <name> scroll»",
    "scare monster":               "Пугает монстров (эффект временный): «you hear maniacal laughter in the distance»",
    "food detection":              "Показывает еду на карте: «Your nose tingles and you smell food.»",
    "teleportation":               "Телепортирует на случайное место уровня (если сменилась комната — узнаётся)",
    "enchant weapon":              "Улучшает оружие: +1 к o_hplus или o_dplus; «your <weapon> glows <blue>»",
    "create monster":              "Создаёт монстра рядом: «you hear a faint cry of anguish in the distance» (если некуда)",
    "remove curse":                "Снимает проклятия со всей экипировки: «you feel in touch with the Universal Onenes»",
    "aggravate monsters":          "Злит всех монстров уровня: «you hear a high pitched humming noise»",
    "protect armor":               "Защищает броню (ISPROT): «your armor is covered by a shimmering <gold> shield»",
}


def extract_block(content: str, marker: str) -> str:
    lines = content.splitlines()
    result = []
    in_block = False
    for line in lines:
        if not in_block:
            if marker in line and "=" in line:
                in_block = True
                result.append(line)
                if "};" in line:
                    break
        else:
            result.append(line)
            if "};" in line:
                break
    return "\n".join(result)


def parse_scr_544(block: str):
    out = []
    for line in block.splitlines():
        m = RE_SCR_544.match(line.strip())
        if m:
            out.append({"name": m.group(1), "prob": m.group(2), "worth": m.group(3)})
    return out


def parse_scr_545j(block: str):
    out = []
    for line in block.splitlines():
        m = RE_SCR_545J.match(line.strip())
        if m:
            out.append({"name": m.group(2), "prob": m.group(3), "worth": m.group(4)})
    return out


def render(items):
    lines = []
    lines.append("# Свитки (Scrolls) — Rogue 5.4.4\n")
    lines.append("| Имя | Prob | Worth | Эффект |")
    lines.append("|---|---|---|---|")
    for it in items:
        lines.append(
            f"| {it['name']} | {it['prob']} | {it['worth']} | {it['effect']} |"
        )
    lines.append("")
    lines.append("## Обозначения\n")
    lines.append("- **Prob** — вес при генерации предмета.")
    lines.append("- **Worth** — стоимость в золоте.")
    lines.append("- **Эффект** — по коду `switch (obj->o_which)` в `scrolls.c`; в кавычках — оригинальные сообщения игры.")
    lines.append("")
    return "\n".join(lines)


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)

    ext544 = Path(sys.argv[1])
    ext545j = Path(sys.argv[2])
    out_file = Path(sys.argv[3])

    t_ext544 = ext544.read_text(encoding="utf-8", errors="replace")
    t_ext545j = ext545j.read_text(encoding="utf-8", errors="replace")

    s544 = parse_scr_544(extract_block(t_ext544, "scr_info["))
    s545j = parse_scr_545j(extract_block(t_ext545j, "scr_info["))

    print(f"5.4.4:  scr_info={len(s544)}")
    print(f"5.4.5j: scr_info={len(s545j)}")

    if len(s544) != len(s545j):
        print("\n! Разное число записей — проверьте парсинг.")
        sys.exit(1)

    items = []
    mismatches = 0
    for i in range(len(s544)):
        name = s544[i]["name"]
        effect = EFFECTS.get(name, "?")
        items.append({
            "name": name,
            "prob": s544[i]["prob"],
            "worth": s544[i]["worth"],
            "effect": effect,
        })
        diffs = []
        if name != s545j[i]["name"]: diffs.append("name")
        if s544[i]["prob"] != s545j[i]["prob"]: diffs.append("prob")
        if s544[i]["worth"] != s545j[i]["worth"]: diffs.append("worth")
        if diffs:
            mismatches += 1
            print(f"  ! {name}: расхождения: {', '.join(diffs)}")

    if mismatches == 0:
        print(f"\nOK: все {len(items)} записей совпали между 5.4.4 и 5.4.5j.")

    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(render(items), encoding="utf-8")
    print(f"\nЗаписано: {out_file}")


if __name__ == "__main__":
    main()
