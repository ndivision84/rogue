#!/usr/bin/env python3
"""
extract_armor.py — Таблица брони Rogue 5.4.4 из extern.c (arm_info[] + a_class[]),
с перекрёстной проверкой по 5.4.5j.

Использование:
    python3 extract_armor.py <extern.c 544> <extern.c 545j> <выход.md>
"""
import re
import sys
from pathlib import Path

RE_ARM_544 = re.compile(
    r'^\{\s*"([^"]+)",\s*(\d+),\s*(\d+),\s*NULL,\s*(?:TRUE|FALSE)\s*\},?.*$'
)
RE_ARM_545J = re.compile(
    r'^\{\s*JSTR_STATIC\("([^"]+)",\s*"([^"]+)"\),\s*(\d+),\s*(\d+),\s*NULL,\s*(?:TRUE|FALSE)\s*\},?.*$'
)
RE_AC = re.compile(r'^\s*(\d+),?\s*/\*\s*([A-Z_]+)\s*\*/')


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


def parse_arm_544(block: str):
    out = []
    for line in block.splitlines():
        m = RE_ARM_544.match(line.strip())
        if m:
            out.append({"name": m.group(1), "prob": m.group(2), "worth": m.group(3)})
    return out


def parse_arm_545j(block: str):
    out = []
    for line in block.splitlines():
        m = RE_ARM_545J.match(line.strip())
        if m:
            out.append({"name": m.group(2), "prob": m.group(3), "worth": m.group(4)})
    return out


def parse_ac(block: str):
    out = []
    for line in block.splitlines():
        m = RE_AC.match(line.strip())
        if m:
            out.append({"ac": m.group(1), "const": m.group(2)})
    return out


def render(items):
    lines = []
    lines.append("# Броня (Armor) — Rogue 5.4.4\n")
    lines.append("| Имя | AC | Prob | Worth |")
    lines.append("|---|---|---|---|")
    for it in items:
        lines.append(f"| {it['name']} | {it['ac']} | {it['prob']} | {it['worth']} |")
    lines.append("")
    lines.append("## Обозначения\n")
    lines.append("- **AC** — класс брони (`a_class`). Нисходящая шкала D&D: **меньше = лучше**.")
    lines.append("- **Prob** — вес при генерации предмета.")
    lines.append("- **Worth** — стоимость в золоте.")
    lines.append("")
    lines.append("## ⚠️ Важное замечание\n")
    lines.append("- Оригинальное руководство утверждает: *«The higher this number is, the more effective the armor»*.")
    lines.append("- Однако массив `a_class[]` (leather=8 … plate=3) и поведение игры показывают обратное:")
    lines.append("  **чем меньше AC, тем лучше защита** (нисходящая шкала).")
    lines.append("- Это расхождение требует проверки по исходному коду (как именно отображается `Arm` в строке")
    lines.append("  состояния) и отдельного примечания в русском переводе.")
    lines.append("")
    return "\n".join(lines)


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)

    ext544 = Path(sys.argv[1])
    ext545j = Path(sys.argv[2])
    out_file = Path(sys.argv[3])

    t544 = ext544.read_text(encoding="utf-8", errors="replace")
    t545j = ext545j.read_text(encoding="utf-8", errors="replace")

    a544 = parse_arm_544(extract_block(t544, "arm_info["))
    a545j = parse_arm_545j(extract_block(t545j, "arm_info["))
    ac544 = parse_ac(extract_block(t544, "a_class["))
    ac545j = parse_ac(extract_block(t545j, "a_class["))

    print(f"5.4.4:  arm_info={len(a544)}, a_class={len(ac544)}")
    print(f"5.4.5j: arm_info={len(a545j)}, a_class={len(ac545j)}")

    if not (len(a544) == len(ac544) == len(a545j) == len(ac545j)):
        print("\n! Разное число записей — проверьте парсинг.")
        sys.exit(1)

    items = []
    mismatches = 0
    for i in range(len(a544)):
        items.append({
            "name": a544[i]["name"],
            "ac": ac544[i]["ac"],
            "prob": a544[i]["prob"],
            "worth": a544[i]["worth"],
        })
        diffs = []
        if a544[i]["name"] != a545j[i]["name"]: diffs.append("name")
        if a544[i]["prob"] != a545j[i]["prob"]: diffs.append("prob")
        if a544[i]["worth"] != a545j[i]["worth"]: diffs.append("worth")
        if ac544[i]["ac"] != ac545j[i]["ac"]: diffs.append("ac")
        if diffs:
            mismatches += 1
            print(f"  ! {a544[i]['name']}: расхождения: {', '.join(diffs)}")

    if mismatches == 0:
        print(f"\nOK: все {len(items)} записей совпали между 5.4.4 и 5.4.5j.")

    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(render(items), encoding="utf-8")
    print(f"\nЗаписано: {out_file}")


if __name__ == "__main__":
    main()
