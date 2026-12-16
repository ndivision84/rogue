#!/usr/bin/env python3
"""
extract_sticks.py — Таблица посохов/жезлов Rogue 5.4.4 из extern.c (ws_info[]) +
эффекты из sticks.c (do_zap(), fix_stick()), с перекрёстной проверкой по 5.4.5j.

Использование:
    python3 extract_sticks.py <extern.c 544> <extern.c 545j> <выход.md>
"""
import re
import sys
from pathlib import Path

RE_WS_544 = re.compile(
    r'^\{\s*"([^"]+)",\s*(\d+),\s*(\d+),\s*NULL,\s*(?:TRUE|FALSE)\s*\},?.*$'
)
RE_WS_545J = re.compile(
    r'^\{\s*JSTR_STATIC\("([^"]+)",\s*"([^"]+)"\),\s*(\d+),\s*(\d+),\s*NULL,\s*(?:TRUE|FALSE)\s*\},?.*$'
)

# Эффекты посохов/жезлов — вручную выверены по switch (obj->o_which) в do_zap().
EFFECTS = {
    "light":         "Освещает комнату: «the room is lit by a shimmering <blue> light»; в коридоре: «the corridor glows and then fades»",
    "invisibility":  "Делает монстра невидимым (ISINVIS)",
    "lightning":     "Бьёт молнией (bolt) в направлении (fire_bolt)",
    "fire":          "Бьёт пламенем (flame) в направлении (fire_bolt)",
    "cold":          "Бьёт льдом (ice) в направлении (fire_bolt)",
    "polymorph":     "Превращает монстра в случайного другого монстра (rnd(26)+'A')",
    "magic missile": "Стреляет магической ракетой (1x4); при промахе: «the missle vanishes with a puff of smoke»",
    "haste monster": "Ускоряет монстра (ISHASTE; снимает ISSLOW)",
    "slow monster":  "Замедляет монстра (ISSLOW; снимает ISHASTE); монстр пропускает ход",
    "drain life":    "Забирает половину HP героя и распределяет по монстрам в комнате; если HP < 2: «you are too weak to use it»",
    "nothing":       "Ничего не делает (WS_NOP); заряд всё равно тратится",
    "teleport away": "Телепортирует монстра в случайное место уровня (не рядом с героем)",
    "teleport to":   "Телепортирует монстра к герою (соседняя клетка по направлению)",
    "cancellation":  "Снимает с монстра магические эффекты (ISINVIS, CANHUH, ISCANC)",
}

# Особые формулы зарядов. Всё, чего нет в словаре, — DEFAULT_CHARGES.
CHARGES = {
    "light": "rnd(10)+10 (10–19)",
}
DEFAULT_CHARGES = "rnd(5)+3 (3–7)"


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


def parse_ws_544(block: str):
    out = []
    for line in block.splitlines():
        m = RE_WS_544.match(line.strip())
        if m:
            out.append({"name": m.group(1), "prob": m.group(2), "worth": m.group(3)})
    return out


def parse_ws_545j(block: str):
    out = []
    for line in block.splitlines():
        m = RE_WS_545J.match(line.strip())
        if m:
            out.append({"name": m.group(2), "prob": m.group(3), "worth": m.group(4)})
    return out


def render(items):
    lines = []
    lines.append("# Посохи и жезлы (Staves and Wands) — Rogue 5.4.4\n")
    lines.append("| Имя | Prob | Worth | Заряды | Эффект |")
    lines.append("|---|---|---|---|---|")
    for it in items:
        lines.append(
            f"| {it['name']} | {it['prob']} | {it['worth']} "
            f"| {it['charges']} | {it['effect']} |"
        )
    lines.append("")
    lines.append("## Обозначения\n")
    lines.append("- **Prob** — вес при генерации предмета.")
    lines.append("- **Worth** — стоимость в золоте.")
    lines.append("- **Заряды** — количество зарядов при генерации (`fix_stick()` в `sticks.c`):")
    lines.append("  у `light` — `rnd(10)+10` (10–19); у остальных — `rnd(5)+3` (3–7). Каждое использование тратит 1 заряд.")
    lines.append("- **Эффект** — по коду `do_zap()` в `sticks.c`; в кавычках — оригинальные сообщения игры.")
    lines.append("")
    lines.append("## Тип (staff / wand)\n")
    lines.append("- В начале каждой игры все 14 посохов/жезлов случайно делятся на **staff** (посох) и **wand** (жезл).")
    lines.append("- Тип влияет на урон в рукопашную (`fix_stick()`): `2x3` для **staff**, `1x1` для **wand**.")
    lines.append("- Урон при броске — `1x1` (не зависит от типа).")
    lines.append("- См. `init.c` и `state.c` (строки ~970–1020) — там назначается `ws_type[]`.")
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

    w544 = parse_ws_544(extract_block(t_ext544, "ws_info["))
    w545j = parse_ws_545j(extract_block(t_ext545j, "ws_info["))

    print(f"5.4.4:  ws_info={len(w544)}")
    print(f"5.4.5j: ws_info={len(w545j)}")

    if len(w544) != len(w545j):
        print("\n! Разное число записей — проверьте парсинг.")
        sys.exit(1)

    items = []
    mismatches = 0
    for i in range(len(w544)):
        name = w544[i]["name"]
        effect = EFFECTS.get(name, "?")
        charges = CHARGES.get(name, DEFAULT_CHARGES)
        items.append({
            "name": name,
            "prob": w544[i]["prob"],
            "worth": w544[i]["worth"],
            "charges": charges,
            "effect": effect,
        })
        diffs = []
        if name != w545j[i]["name"]: diffs.append("name")
        if w544[i]["prob"] != w545j[i]["prob"]: diffs.append("prob")
        if w544[i]["worth"] != w545j[i]["worth"]: diffs.append("worth")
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
