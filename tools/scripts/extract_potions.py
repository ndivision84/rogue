#!/usr/bin/env python3
"""
extract_potions.py — Таблица зелий Rogue 5.4.4 из extern.c (pot_info[]) и
potions.c (p_actions[] + switch-эффекты), с перекрёстной проверкой по 5.4.5j.

Использование:
    python3 extract_potions.py <extern.c 544> <potions.c 544> \
        <extern.c 545j> <potions.c 545j> <выход.md>
"""
import re
import sys
from pathlib import Path

RE_POT_544 = re.compile(
    r'^\{\s*"([^"]+)",\s*(\d+),\s*(\d+),\s*NULL,\s*(?:TRUE|FALSE)\s*\},?.*$'
)
RE_POT_545J = re.compile(
    r'^\{\s*JSTR_STATIC\("([^"]+)",\s*"([^"]+)"\),\s*(\d+),\s*(\d+),\s*NULL,\s*(?:TRUE|FALSE)\s*\},?.*$'
)
RE_PACT = re.compile(
    r'^\{\s*([A-Za-z0-9_]+)\s*,\s*([A-Za-z0-9_]+)\s*,\s*([A-Za-z0-9_]+)\b'
)

# Эффекты зелий — вручную выверены по switch (obj->o_which) в potions.c.
EFFECTS = {
    "confusion":         "Спутанность: «what a tripy feeling!» / «wait, what's going on here…»",
    "hallucination":     "Галлюцинации: «Oh, wow! Everything seems so cosmic!»",
    "poison":            "Снижает силу (Str) на 1–3; «you feel very sick now»",
    "gain strength":     "Повышает силу на 1; «you feel stronger… bulging muscles!»",
    "see invisible":     "Видит невидимых (CANSEE); «this potion tastes like <fruit> juice»",
    "healing":           "Восстанавливает HP: +roll(lvl, 4); «you begin to feel better»",
    "monster detection": "Показывает монстров на карте на HUHDURATION ходов",
    "magic detection":   "Показывает магические предметы на уровне (MAGIC)",
    "raise level":       "Повышает уровень опыта (raise_level); «you suddenly feel much more skillful»",
    "extra healing":     "Восстанавливает HP: +roll(lvl, 8); может поднять max_hp; «you begin to feel much better»",
    "haste self":        "Ускоряет (add_haste); «you feel yourself moving much faster»",
    "restore strength":  "Восстанавливает силу до максимума; «it makes you feel warm all over»",
    "blindness":         "Ослепляет (ISBLIND); «a cloak of darkness falls around you»",
    "levitation":        "Левитация (ISLEVIT); «you start to float in the air»",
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


def parse_pot_info_544(block: str):
    out = []
    for line in block.splitlines():
        m = RE_POT_544.match(line.strip())
        if m:
            out.append({"name": m.group(1), "prob": m.group(2), "worth": m.group(3)})
    return out


def parse_pot_info_545j(block: str):
    out = []
    for line in block.splitlines():
        m = RE_POT_545J.match(line.strip())
        if m:
            out.append({"name": m.group(2), "prob": m.group(3), "worth": m.group(4)})
    return out


def parse_p_actions(block: str):
    out = []
    for line in block.splitlines():
        m = RE_PACT.match(line.strip())
        if m:
            out.append({
                "flags": m.group(1),
                "daemon": m.group(2),
                "time": m.group(3),
            })
    return out


def dash(s: str) -> str:
    return "—" if s in ("0", "NULL") else s


def render(items):
    lines = []
    lines.append("# Зелья (Potions) — Rogue 5.4.4\n")
    lines.append("| Имя | Prob | Worth | Флаги | Длит. | Эффект |")
    lines.append("|---|---|---|---|---|---|")
    for it in items:
        lines.append(
            f"| {it['name']} | {it['prob']} | {it['worth']} "
            f"| {dash(it['flags'])} | {dash(it['time'])} | {it['effect']} |"
        )
    lines.append("")
    lines.append("## Обозначения\n")
    lines.append("- **Prob** — вес при генерации предмета.")
    lines.append("- **Worth** — стоимость в золоте.")
    lines.append("- **Флаги** — статус-флаг (`ISHUH`, `ISHALU`, `CANSEE`, `ISBLIND`, `ISLEVIT`); `—` — эффект мгновенный.")
    lines.append("- **Длит.** — длительность эффекта (`HUHDURATION`, `SEEDURATION`, `HEALTIME`); `—` — эффект мгновенный.")
    lines.append("- **Эффект** — по коду `switch (obj->o_which)` в `potions.c`; в кавычках — оригинальные сообщения игры.")
    lines.append("")
    return "\n".join(lines)


def main():
    if len(sys.argv) != 6:
        print(__doc__)
        sys.exit(1)

    ext544 = Path(sys.argv[1])
    pot544 = Path(sys.argv[2])
    ext545j = Path(sys.argv[3])
    pot545j = Path(sys.argv[4])
    out_file = Path(sys.argv[5])

    t_ext544 = ext544.read_text(encoding="utf-8", errors="replace")
    t_pot544 = pot544.read_text(encoding="utf-8", errors="replace")
    t_ext545j = ext545j.read_text(encoding="utf-8", errors="replace")
    t_pot545j = pot545j.read_text(encoding="utf-8", errors="replace")

    p544 = parse_pot_info_544(extract_block(t_ext544, "pot_info["))
    p545j = parse_pot_info_545j(extract_block(t_ext545j, "pot_info["))
    a544 = parse_p_actions(extract_block(t_pot544, "p_actions["))
    a545j = parse_p_actions(extract_block(t_pot545j, "p_actions["))

    print(f"5.4.4:  pot_info={len(p544)}, p_actions={len(a544)}")
    print(f"5.4.5j: pot_info={len(p545j)}, p_actions={len(a545j)}")

    if not (len(p544) == len(a544) == len(p545j) == len(a545j)):
        print("\n! Разное число записей — проверьте парсинг.")
        sys.exit(1)

    items = []
    mismatches = 0
    for i in range(len(p544)):
        name = p544[i]["name"]
        effect = EFFECTS.get(name, "?")
        items.append({
            "name": name,
            "prob": p544[i]["prob"],
            "worth": p544[i]["worth"],
            "flags": a544[i]["flags"],
            "time": a544[i]["time"],
            "effect": effect,
        })
        diffs = []
        if name != p545j[i]["name"]: diffs.append("name")
        if p544[i]["prob"] != p545j[i]["prob"]: diffs.append("prob")
        if p544[i]["worth"] != p545j[i]["worth"]: diffs.append("worth")
        if a544[i]["flags"] != a545j[i]["flags"]: diffs.append("flags")
        if a544[i]["daemon"] != a545j[i]["daemon"]: diffs.append("daemon")
        if a544[i]["time"] != a545j[i]["time"]: diffs.append("time")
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
